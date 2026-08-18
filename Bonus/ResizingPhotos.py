#make sure to cahnge the input and output path

import os
from PIL import Image

# 1. Set the paths using raw strings (r"...") to prevent Windows path escaping
INPUT_DIR = r"D:\00_Main\Dataset\1_Raw_Dataset"
OUTPUT_DIR = r"D:\00_Main\Dataset\2_Optimized_Dataset"

TARGET_SIZE = (224, 224)

print("🚀 Starting local image optimization...")

for root, dirs, files in os.walk(INPUT_DIR):
    for file in files:
        if file.lower().endswith(('.png', '.jpg', '.jpeg', '.webp')):
            # Get current image path
            img_path = os.path.join(root, file)
            
            # Calculate output path structure
            relative_path = os.path.relpath(root, INPUT_DIR)
            save_subdir = os.path.join(OUTPUT_DIR, relative_path)
            os.makedirs(save_subdir, exist_ok=True)
            
            # Open, resize, and compress the image
            try:
                with Image.open(img_path) as img:
                    # Convert to RGB (handles PNG transparency conversions smoothly)
                    img = img.convert("RGB")
                    # Resize using high-quality resampling
                    img_resized = img.resize(TARGET_SIZE, Image.Resampling.LANCZOS)
                    
                    # Save with compression optimization
                    img_resized.save(os.path.join(save_subdir, file), "JPEG", quality=85)
            except Exception as e:
                print(f"❌ Skipped broken file {file}: {e}")

print(f"🎉 Done! Your optimized images are ready in: '{OUTPUT_DIR}'")