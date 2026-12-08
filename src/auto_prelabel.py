import argparse
import contextlib
import json
import math
import sys
from pathlib import Path


DEFAULT_MANIFEST = "/lab/qc/pack_manifest.jsonl"
DEFAULT_IMAGES = "/lab/data/images"
DEFAULT_OUTPUT = "/lab/work/ai"
SEG_ROOT = Path("/work")
SAM3_ROOT = SEG_ROOT / "vendor" / "sam3"
SAM3_CHECKPOINT = Path("/work/models/checkpoints/sam3.pt")
PROMPTS = (
    ("person", "person"),
    ("child car seat", "child_seat"),
    ("bag", "item"),
    ("backpack", "item"),
    ("suitcase", "item"),
    ("cardboard box", "item"),
)
LABEL_ORDER = ("person", "child_seat", "item")
COCO_KEYPOINT_ORDER = (
    "nose",
    "left_eye",
    "right_eye",
    "left_ear",
    "right_ear",
    "left_shoulder",
    "right_shoulder",
    "left_elbow",
    "right_elbow",
    "left_wrist",
    "right_wrist",
    "left_hip",
    "right_hip",
    "left_knee",
    "right_knee",
    "left_ankle",
    "right_ankle",
)


def parse_args(argv=None):
    parser = argparse.ArgumentParser(prog="auto_prelabel")
    parser.add_argument("--stage", required=True, choices=("detect", "pose"))
    parser.add_argument("--manifest", default=DEFAULT_MANIFEST)
    parser.add_argument("--images", default=DEFAULT_IMAGES)
    parser.add_argument("--output", default=DEFAULT_OUTPUT)
    parser.add_argument("--overwrite", action="store_true")
    return parser.parse_args(argv)


def read_manifest(path):
    if not path.is_file():
        raise FileNotFoundError(f"Manifest not found: {path}")
    rows = []
    seen = set()
    with path.open("r", encoding="utf-8") as handle:
        for line_number, raw_line in enumerate(handle, 1):
            line = raw_line.strip()
            if not line:
                continue
            try:
                row = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(f"Invalid JSON in manifest line {line_number}: {exc}") from exc
            if not isinstance(row, dict):
                raise ValueError(f"Manifest line {line_number} is not an object")
            file_name = row.get("file_name")
            if not isinstance(file_name, str) or not file_name:
                raise ValueError(f"Manifest line {line_number} has no file_name")
            if "/" in file_name or "\\" in file_name or file_name in (".", ".."):
                raise ValueError(f"Manifest line {line_number} has unsafe file_name: {file_name}")
            if file_name in seen:
                raise ValueError(f"Duplicate file_name in manifest: {file_name}")
            seen.add(file_name)
            rows.append(row)
    if not rows:
        raise ValueError(f"Manifest is empty: {path}")
    return rows


def output_name(file_name):
    stem = Path(file_name).stem
    if not stem:
        raise ValueError(f"Invalid file_name for output naming: {file_name}")
    return f"{stem}.json"


def output_paths(rows, output_dir, stage):
    return [output_dir / stage / output_name(row["file_name"]) for row in rows]


def check_no_overwrite(paths, overwrite):
    if overwrite:
        return
    existing = [str(path) for path in paths if path.exists()]
    if existing:
        raise FileExistsError(
            "Refusing to overwrite existing output files: "
            + ", ".join(existing)
            + ". Pass --overwrite to replace them."
        )


def write_json(path, payload):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        json.dump(payload, handle, indent=2, ensure_ascii=False)
        handle.write("\n")


def validate_image(images_dir, file_name):
    if not images_dir.is_dir():
        raise NotADirectoryError(f"Images directory not found: {images_dir}")
    path = images_dir / file_name
    if not path.is_file():
        raise FileNotFoundError(f"Image not found: {path}")
    return path


def validate_bbox(value):
    if not isinstance(value, (list, tuple)) or len(value) != 4:
        raise ValueError(f"Invalid bbox: {value!r}")
    bbox = [float(item) for item in value]
    if not all(math.isfinite(item) for item in bbox):
        raise ValueError(f"Non-finite bbox: {bbox}")
    if bbox[2] <= bbox[0] or bbox[3] <= bbox[1]:
        raise ValueError(f"Degenerate bbox: {bbox}")
    return bbox


def validate_selected_inputs(images_dir, rows, stage, output_dir):
    if not images_dir.is_dir():
        raise NotADirectoryError(f"Images directory not found: {images_dir}")
    for row in rows:
        validate_image(images_dir, row["file_name"])
        if stage != "pose":
            continue
        detect_path = output_dir / "detect" / output_name(row["file_name"])
        if not detect_path.is_file():
            raise FileNotFoundError(f"Detect result not found: {detect_path}")
        with detect_path.open("r", encoding="utf-8") as handle:
            detect_data = json.load(handle)
        if not isinstance(detect_data, dict):
            raise ValueError(f"Invalid detect result: {detect_path}")
        if detect_data.get("filename") != row["file_name"]:
            raise ValueError(f"Detect result filename mismatch: {detect_path}")
        detections = detect_data.get("detections")
        if not isinstance(detections, list):
            raise ValueError(f"Invalid detect result: {detect_path}")
        persons = [
            item
            for item in detections
            if isinstance(item, dict) and item.get("label") == "person"
        ]
        for item in persons:
            validate_bbox(item.get("bbox"))


def nms_per_label(detections):
    import torch
    from torchvision.ops import nms

    kept = []
    for label in LABEL_ORDER:
        group = [item for item in detections if item["label"] == label]
        if not group:
            continue
        boxes = torch.tensor([item["bbox"] for item in group], dtype=torch.float32)
        scores = torch.tensor([item["confidence"] for item in group], dtype=torch.float32)
        indices = nms(boxes, scores, 0.5).tolist()
        kept.extend(group[index] for index in indices)
    return kept


def run_detect(args, rows, output_dir):
    import torch
    from PIL import Image

    if not SAM3_CHECKPOINT.is_file():
        raise FileNotFoundError(f"SAM3 checkpoint not found: {SAM3_CHECKPOINT}")
    sys.path.insert(0, str(SAM3_ROOT))
    from sam3.model.sam3_image_processor import Sam3Processor
    from sam3.model_builder import build_sam3_image_model

    device = "cuda" if torch.cuda.is_available() else "cpu"
    model = build_sam3_image_model(
        checkpoint_path=str(SAM3_CHECKPOINT),
        device=device,
        eval_mode=True,
        load_from_HF=False,
    )
    processor = Sam3Processor(model, device=device, confidence_threshold=0.25)
    if device == "cuda":
        autocast = torch.autocast(device_type="cuda", dtype=torch.bfloat16)
    else:
        autocast = contextlib.nullcontext()
    try:
        for index, row in enumerate(rows, 1):
            with torch.inference_mode(), autocast:
                image_path = validate_image(Path(args.images), row["file_name"])
                image = Image.open(image_path).convert("RGB")
                state = processor.set_image(image)
                detections = []
                for prompt, label in PROMPTS:
                    processor.reset_all_prompts(state)
                    output = processor.set_text_prompt(prompt=prompt, state=state)
                    boxes = output.get("boxes")
                    scores = output.get("scores")
                    if boxes is None or scores is None or len(scores) == 0:
                        continue
                    boxes = boxes.detach().float().cpu().tolist()
                    scores = scores.detach().float().cpu().tolist()
                    for box, score in zip(boxes, scores):
                        detections.append(
                            {
                                "label": label,
                                "prompt": prompt,
                                "bbox": [float(value) for value in box],
                                "confidence": float(score),
                            }
                        )
                detections = nms_per_label(detections)
            payload = {
                "model": "sam3",
                "filename": row["file_name"],
                "detections": detections,
            }
            write_json(output_dir / "detect" / output_name(row["file_name"]), payload)
            print(f"detect {index}/{len(rows)}: {row['file_name']}", flush=True)
            del state, output, image
        return len(rows)
    finally:
        del processor
        del model
        if torch.cuda.is_available():
            torch.cuda.empty_cache()


def run_pose(args, rows, output_dir):
    import numpy as np
    import torch
    from PIL import Image

    if not torch.cuda.is_available():
        raise RuntimeError("CUDA is required for the pose stage")
    sys.path.insert(0, str(SEG_ROOT))
    import cvat_agent.sapiens_infer as sapiens_infer

    model = sapiens_infer.load_pose_model()
    try:
        for index, row in enumerate(rows, 1):
            image_path = validate_image(Path(args.images), row["file_name"])
            detect_path = output_dir / "detect" / output_name(row["file_name"])
            if not detect_path.is_file():
                raise FileNotFoundError(f"Detect result not found: {detect_path}")
            with detect_path.open("r", encoding="utf-8") as handle:
                detect_data = json.load(handle)
            if not isinstance(detect_data, dict):
                raise ValueError(f"Invalid detect result: {detect_path}")
            if detect_data.get("filename") != row["file_name"]:
                raise ValueError(f"Detect result filename mismatch: {detect_path}")
            detections = detect_data.get("detections")
            if not isinstance(detections, list):
                raise ValueError(f"Invalid detect result: {detect_path}")
            persons = [
                (detection_index, item)
                for detection_index, item in enumerate(detections)
                if isinstance(item, dict) and item.get("label") == "person"
            ]
            image = Image.open(image_path).convert("RGB")
            image_array = np.asarray(image)
            pose_detections = []
            for detection_index, detection in persons:
                bbox = validate_bbox(detection.get("bbox"))
                tensor, center, scale = sapiens_infer.prepare_image(image_array, bbox)
                tensor = tensor.to(device="cuda", dtype=torch.bfloat16)
                with torch.inference_mode(), torch.autocast(device_type="cuda", dtype=torch.bfloat16):
                    heatmaps = model(tensor).float().cpu().numpy()
                points = sapiens_infer.decode_heatmaps(heatmaps[0], center, scale, image.size)
                pose_detections.append(
                    {
                        "detection_index": detection_index,
                        "bbox": bbox,
                        "keypoints": points,
                    }
                )
                del tensor, heatmaps
            payload = {
                "model": "sapiens_1b",
                "filename": row["file_name"],
                "keypoint_format": "COCO17",
                "coordinate_format": "x,y,score",
                "keypoint_order": list(COCO_KEYPOINT_ORDER),
                "detections": pose_detections,
            }
            write_json(output_dir / "pose" / output_name(row["file_name"]), payload)
            print(f"pose {index}/{len(rows)}: {row['file_name']}", flush=True)
            del image, image_array
        return len(rows)
    finally:
        cache = getattr(sapiens_infer, "_model_cache", None)
        if isinstance(cache, dict):
            cache.clear()
        del model
        torch.cuda.empty_cache()


def main(argv=None):
    args = parse_args(argv)
    manifest_path = Path(args.manifest)
    output_dir = Path(args.output)
    rows = read_manifest(manifest_path)
    if args.stage == "detect":
        selected = rows
    else:
        for row in rows:
            if "pose_required" in row and not isinstance(row["pose_required"], bool):
                raise ValueError(f"pose_required must be boolean for {row['file_name']}")
        selected = [row for row in rows if row.get("pose_required") is True]
        if not selected:
            raise ValueError("Manifest has no images with pose_required=true")
    stems = [Path(row["file_name"]).stem for row in selected]
    if len(stems) != len(set(stems)):
        raise ValueError("Selected manifest entries produce duplicate output names")
    paths = output_paths(selected, output_dir, args.stage)
    check_no_overwrite(paths, args.overwrite)
    validate_selected_inputs(Path(args.images), selected, args.stage, output_dir)
    (output_dir / args.stage).mkdir(parents=True, exist_ok=True)
    if args.stage == "detect":
        count = run_detect(args, selected, output_dir)
    else:
        count = run_pose(args, selected, output_dir)
    print(f"{args.stage}: wrote {count} result files to {output_dir / args.stage}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
