import os

dataset_path = "dataset/raw/msl-images"

print("Dataset exists:", os.path.exists(dataset_path))

if os.path.exists(dataset_path):
    print("\nMain contents:")
    for item in os.listdir(dataset_path)[:20]:
        print(item)