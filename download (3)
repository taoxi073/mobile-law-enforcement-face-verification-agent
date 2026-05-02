"""
Mobile Law-Enforcement Face Verification Agent

This is a lightweight project scaffold for identity verification experiments.
The full model implementation can be extended with FaceNet/OpenCV/PyTorch.
"""

from pathlib import Path


DATASET_ROOT = Path("dataset")
GALLERY_DIR = DATASET_ROOT / "gallery"
PROBE_DIR = DATASET_ROOT / "probe"
UNKNOWN_DIR = DATASET_ROOT / "unknown"


def check_dataset_structure() -> None:
    """Check whether the expected dataset folders exist."""
    required_dirs = [GALLERY_DIR, PROBE_DIR, UNKNOWN_DIR]
    for folder in required_dirs:
        if folder.exists():
            print(f"[OK] {folder}")
        else:
            print(f"[MISSING] {folder}")


def main() -> None:
    print("Mobile Law-Enforcement Face Verification Agent")
    print("Checking dataset structure...")
    check_dataset_structure()


if __name__ == "__main__":
    main()
