"""
======================================================================
PLU ScanAssist - Automated Video-to-Dataset Pipeline
======================================================================
Overview:
An automated tool that converts raw video files directly into an 
optimized image dataset ready for machine learning model training.

How It Works & Key Features:
1. Interactive GUI Input: Opens a native file explorer to select 
   multiple videos and prompts for the target extraction FPS.
2. Smart Default Path: Saves directly to the system Pictures directory 
   by default, with an optional prompt to change destination.
3. Smart Auto-Routing: Automatically generates category folders by 
   stripping trailing numbers and spaces from video filenames.
4. In-Memory Optimization: Resizes frames directly to 224x224 (LANCZOS) 
   and compresses them to JPEG (85% quality)—bypassing raw image storage.
5. Dual Real-Time Monitoring: Displays detailed live logs in the terminal 
   and updates a live UI progress window with active frame counts.
======================================================================
"""

import os
import cv2
import tkinter as tk
from tkinter import filedialog, simpledialog, messagebox
from PIL import Image

def process_video_to_optimized_dataset(video_path, base_output_dir, frames_per_second, target_size, progress_var, root):
    video_name = os.path.splitext(os.path.basename(video_path))[0]
    category_name = video_name.rstrip(" _-0123456789").strip()
    
    output_folder = os.path.join(base_output_dir, category_name)
    if not os.path.exists(output_folder):
        os.makedirs(output_folder, exist_ok=True)
        
    cam = cv2.VideoCapture(video_path)
    if not cam.isOpened():
        print(f"❌ Error: Could not open {video_path}")
        return
        
    fps = cam.get(cv2.CAP_PROP_FPS)
    hop_interval = max(1, int(fps / frames_per_second))
    
    current_frame = 0
    saved_count = 0
    
    print(f"🚀 Processing video: [{video_name}] -> Auto-Routing to folder: [{category_name}]...")
    
    progress_var.set(f"Processing: {video_name}...")
    root.update() 
    
    while True:
        ret, frame = cam.read()
        if not ret:
            break
            
        if current_frame % hop_interval == 0:
            image_name = f"{video_name}_frame_{saved_count:04d}.jpg"
            save_path = os.path.join(output_folder, image_name)
            
            try:
                frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                img = Image.fromarray(frame_rgb)
                img_resized = img.resize(target_size, Image.Resampling.LANCZOS)
                img_resized.save(save_path, "JPEG", quality=85)
                saved_count += 1
                
                if saved_count % 5 == 0:
                    progress_var.set(f"Processing: {video_name}\nExtracted {saved_count} frames...")
                    root.update()
                    
            except Exception as e:
                print(f"❌ Skipped frame {saved_count}: {e}")
            
        current_frame += 1
        
    cam.release()
    print(f"🎉 Done! Extracted & optimized {saved_count} frames directly to: '{output_folder}'\n")

def main():
    root = tk.Tk()
    root.withdraw()
    
    # 1. Select Video Files
    video_paths = filedialog.askopenfilenames(
        title="Select Raw Videos to Process",
        filetypes=[("Video Files", "*.mp4 *.avi *.mov *.mkv")]
    )
    
    if not video_paths:
        return

    # 2. Set FPS Extraction Rate
    fps_input = simpledialog.askinteger(
        "Frames Per Second", 
        "Enter the FPS to extract:\n(e.g., 20 for fast movement, 7 for slow)",
        initialvalue=7,
        minvalue=1,
        maxvalue=60
    )

    if not fps_input:
        return
    
    # 3. Universal Cross-Platform Default Directory
    default_dir = os.path.join(os.path.expanduser("~"), "Pictures", "Compressed_Dataset")
    
    # 4. Ask User if they want to use default location or customize
    use_default = messagebox.askyesno(
        "Output Folder Selection",
        f"Save output to default directory?\n\nDefault: {default_dir}"
    )
    
    if use_default:
        master_optimized_dir = default_dir
    else:
        master_optimized_dir = filedialog.askdirectory(
            title="Select Custom Output Folder",
            initialdir=default_dir
        )
        # Fallback to default if user closes dialog without selecting
        if not master_optimized_dir:
            master_optimized_dir = default_dir

    if not os.path.exists(master_optimized_dir):
        os.makedirs(master_optimized_dir, exist_ok=True)
    
    # --- Loading Window ---
    loading_window = tk.Toplevel(root)
    loading_window.title("Palmyra ScanAssist Pipeline")
    loading_window.geometry("350x150")
    
    tk.Label(loading_window, text="⚙️ Extracting & Compressing...", font=("Arial", 12, "bold")).pack(pady=15)
    
    progress_var = tk.StringVar()
    progress_var.set("Preparing to process...")
    tk.Label(loading_window, textvariable=progress_var, font=("Arial", 10)).pack(pady=5)
    
    root.update()
    
    # --- Processing Loop ---
    for vp in video_paths:
        process_video_to_optimized_dataset(
            video_path=vp, 
            base_output_dir=master_optimized_dir, 
            frames_per_second=fps_input,
            target_size=(224, 224),
            progress_var=progress_var,
            root=root
        )
        
    loading_window.destroy()
    messagebox.showinfo("Success!", f"Successfully processed {len(video_paths)} video(s)!\n\nImages are saved in:\n{master_optimized_dir}")

if __name__ == "__main__":
    main()