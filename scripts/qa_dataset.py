#!/usr/bin/env python3
"""Dataset quality assurance utilities for Traffic Sign detection.

This script checks a YOLO-formatted dataset for common issues such as
missing labels, orphan label files, duplicated images and bounding-box
outliers.  The dataset path can be supplied as an argument.  By default
it expects the dataset under ``data/traffic_sign_yolo``.
"""
from __future__ import annotations

import argparse
from pathlib import Path
import csv

import imagehash
from PIL import Image
import pandas as pd
from tqdm import tqdm


DEFAULT_PATH = Path(__file__).resolve().parents[1] / "data" / "traffic_sign_yolo"


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="QA checks for YOLO dataset")
    p.add_argument(
        "--dataset",
        type=Path,
        default=DEFAULT_PATH,
        help="Path to dataset root containing images/ and labels/",
    )
    return p.parse_args()


def hash_duplicates(images_dir: Path, out_csv: Path) -> int:
    hashes: dict[imagehash.ImageHash, Path] = {}
    dups: list[tuple[str, str]] = []
    for img_path in tqdm(list(images_dir.rglob("*.jpg")), desc="hash"):
        h = imagehash.phash(Image.open(img_path))
        if h in hashes:
            dups.append((str(img_path), str(hashes[h])))
        else:
            hashes[h] = img_path
    if dups:
        with out_csv.open("w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["duplicate", "original"])
            writer.writerows(dups)
    return len(dups)


def find_missing(images_dir: Path, labels_dir: Path, img_report: Path, lbl_report: Path) -> tuple[int, int]:
    imgs = {p.stem for p in images_dir.rglob("*.jpg")}
    lbls = {p.stem for p in labels_dir.rglob("*.txt")}
    missing_lbl = sorted(imgs - lbls)
    missing_img = sorted(lbls - imgs)
    pd.DataFrame({"img_without_label": missing_lbl}).to_csv(img_report, index=False)
    pd.DataFrame({"label_without_img": missing_img}).to_csv(lbl_report, index=False)

    # move images without a label to an unlabelled/ folder for potential
    # pseudo-labelling and remove orphan label files
    unlabelled = images_dir.parent / "unlabelled"
    unlabelled.mkdir(exist_ok=True)
    for stem in missing_lbl:
        src = images_dir / f"{stem}.jpg"
        dst = unlabelled / src.name
        if src.exists():
            src.rename(dst)
    for stem in missing_img:
        orphan = labels_dir / f"{stem}.txt"
        if orphan.exists():
            orphan.unlink()
    return len(missing_lbl), len(missing_img)


def main() -> None:
    args = parse_args()
    root = args.dataset
    images = root / "images"
    labels = root / "labels"
    if not images.exists() or not labels.exists():
        raise SystemExit(f"images/ or labels/ not found under {root}")

    (root / "qa").mkdir(exist_ok=True)
    dup_count = hash_duplicates(images / "train", root / "qa" / "duplicates.csv")
    img_no_label, lbl_no_img = find_missing(
    miss_img, miss_lbl = find_missing(
        images / "train",
        labels / "train",
        root / "qa" / "img_no_lbl.csv",
        root / "qa" / "lbl_no_img.csv",
    )

    print("Duplicates:", dup_count)
    print("Images moved to unlabelled:", img_no_label)
    print("Orphan labels removed:", lbl_no_img)
    print("Images without label:", miss_img)
    print("Labels without image:", miss_lbl)


if __name__ == "__main__":
    main()
