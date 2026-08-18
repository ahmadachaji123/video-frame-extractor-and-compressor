# Video Frame Extractor & Compressor 🚀

A quick tool to turn raw video files directly into compressed, organized image datasets for machine learning training.

---

## 💡 Why Use This?

Taking hundreds of photos for a dataset takes too long. Recording a quick video is much faster! 

However, converting video to dataset images usually causes two problems:
1. **Takes up too much space:** Raw extracted frames take up gigabytes of storage.
2. **Messy file management:** You have to manually create folders and rename files for every category.

**This app solves both.** It extracts frames, resizes them, compresses them, and places them in the correct folder **all in one step** before saving to your disk.

---

## ✨ Features

* **Saves Disk Space:** Resizes and compresses images in memory so your hard drive doesn't fill up with raw files.
* **Auto Folder Routing:** Automatically names and creates category folders based on your video file names.
* **Easy Interface:** Select multiple videos at once and choose your extraction speed (FPS) using simple pop-ups.
* **Live Progress:** Displays active frame counts in a loading window and terminal output.
* **Flexible Saving:** Saves to your system's `Pictures/PLU_Dataset` folder by default, or lets you choose a custom location.

---

## 📁 Files in This Repository

* `ExtractFrames_and_CompressPhotos_V1.4.py` – The main app with the full interface and automatic features.
* `extract_frames.py` – Standalone script that only extracts raw video frames.
* `ResizingPhotos.py` – Standalone script that resizes and compresses existing photo folders.

> *Note: The standalone scripts require you to change the input and output file paths manually inside the code.*

---

## ⚙️ Settings Used

* **Image Size:** 224 × 224 pixels (Standard for models like MobileNet)
* **Format:** JPEG (85% Quality)

