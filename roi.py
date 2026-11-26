import os
import random
import shutil

# ===== CONFIG =====
FOLDER_PATH = "/home/jaideep/Downloads"
IMAGE_EXTS = [".jpg", ".jpeg", ".png"]
PREFIX = "fra"
# ==================

# Collect image–txt pairs
pairs = []
for file in os.listdir(FOLDER_PATH):
    name, ext = os.path.splitext(file)
    if ext.lower() in IMAGE_EXTS:
        txt_file = name + ".txt"
        if os.path.exists(os.path.join(FOLDER_PATH, txt_file)):
            pairs.append((file, txt_file))

print(f"Found {len(pairs)} image-annotation pairs")

# Shuffle pairs
random.shuffle(pairs)

# Temporary folder to avoid overwrite issues
temp_dir = os.path.join(FOLDER_PATH, "temp_rename")
os.makedirs(temp_dir, exist_ok=True)

# Rename into temp folder
for idx, (img, txt) in enumerate(pairs, start=1):
    new_img = f"{PREFIX}{idx}.jpg"
    new_txt = f"{PREFIX}{idx}.txt"

    shutil.move(os.path.join(FOLDER_PATH, img),
                os.path.join(temp_dir, new_img))
    shutil.move(os.path.join(FOLDER_PATH, txt),
                os.path.join(temp_dir, new_txt))

# Move back to original folder
for file in os.listdir(temp_dir):
    shutil.move(os.path.join(temp_dir, file), FOLDER_PATH)

os.rmdir(temp_dir)

print("✅ Shuffle and renaming completed successfully")
