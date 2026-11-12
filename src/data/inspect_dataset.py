
from pathlib import Path
from collections import Counter

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATASET_PATH = PROJECT_ROOT / "dataset" / "raw" / "msl-images"
IMAGE_PATH = DATASET_PATH / "calibrated"

SPLITS = ["train", "val", "test"]


def read_class_mapping():
    mapping_file = DATASET_PATH / "msl_synset_words-indexed.txt"
    mapping = {}

    with open(mapping_file, "r", encoding="utf-8") as file:
        for line in file:
            parts = line.strip().split(maxsplit=1)

            if len(parts) == 2 and parts[0].isdigit():
                mapping[int(parts[0])] = parts[1]

    return mapping


def read_split(split):
    file_path = DATASET_PATH / f"{split}-calibrated-shuffled.txt"
    samples = []

    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            parts = line.strip().split()

            if len(parts) == 2:
                image, label = parts
                samples.append((image, int(label)))

    return samples


def main():
    print("=" * 50)
    print("MARS DATASET AUDIT")
    print("=" * 50)

    mapping = read_class_mapping()

    print(f"\nNumber of classes: {len(mapping)}")

    print("\nClass names:")
    for class_id, class_name in mapping.items():
        print(f"{class_id:2}: {class_name}")

    all_images = {
        path.relative_to(DATASET_PATH).as_posix()
        for path in IMAGE_PATH.rglob("*")
        if path.is_file() and path.suffix.lower() == ".jpg"
    }

    print(f"\nActual images: {len(all_images)}")

    all_listed = []
    missing_images = []
    unknown_labels = []

    for split in SPLITS:
        samples = read_split(split)
        paths = [image for image, label in samples]
        labels = [label for image, label in samples]

        all_listed.extend(paths)

        missing = [
            image for image in paths
            if not (DATASET_PATH / image).is_file()
        ]

        missing_images.extend(missing)

        unknown = [label for label in labels if label not in mapping]
        unknown_labels.extend(unknown)

        print(f"\n{split.upper()} SET")
        print(f"Images: {len(samples)}")
        print(f"Classes represented: {len(set(labels))}")
        print(f"Missing images: {len(missing)}")

        print("Class distribution:")
        for class_id, count in sorted(Counter(labels).items()):
            print(f"  {mapping.get(class_id, 'UNKNOWN')}: {count}")

    duplicates = [
        image for image, count in Counter(all_listed).items()
        if count > 1
    ]

    listed_set = set(all_listed)
    extra_images = sorted(all_images - listed_set)

    print("\n" + "=" * 50)
    print("DATA QUALITY CHECKS")
    print("=" * 50)

    print(f"Listed images: {len(all_listed)}")
    print(f"Unique listed images: {len(listed_set)}")
    print(f"Duplicate references: {len(duplicates)}")
    print(f"Missing images: {len(missing_images)}")
    print(f"Unknown labels: {len(unknown_labels)}")
    print(f"Extra images: {len(extra_images)}")

    print("\nFirst 15 extra images:")
    for image in extra_images[:15]:
        print(image)


if __name__ == "__main__":
    main()
