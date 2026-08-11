import os
import zipfile
import shutil

print("=== Skin Disease Dataset Downloader ===")
print("Please ensure you have installed the kaggle CLI: pip install kaggle")
print("And placed your kaggle.json in ~/.kaggle/kaggle.json (or C:\\Users\\<User>\\.kaggle\\kaggle.json on Windows)")
print("\nSince there isn't a single Kaggle dataset that perfectly matches your 22 classes out of the box,")
print("you will typically need to download a large dataset like HAM10000 or a combined dataset.")
print("\nExample Command to download a dataset:")
print("os.system('kaggle datasets download -d kmader/skin-cancer-mnist-ham10000')")
print("\nOnce downloaded, you can extract it:")
# Example extraction logic
# with zipfile.ZipFile("skin-cancer-mnist-ham10000.zip", 'r') as zip_ref:
#     zip_ref.extractall("temp_dataset")

print("\nPlease manually download your preferred dataset images and place them into the corresponding folders in:")
print(" - dataset/train/")
print(" - dataset/test/")
