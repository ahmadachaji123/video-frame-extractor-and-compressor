# make sure to go at the end of the code to cahnge the output directary and set the path of the required video 

import cv2
import os

def extract_frames_smart(video_path, output_folder, frames_per_second=7):
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
        
    video_name = os.path.splitext(os.path.basename(video_path))[0]
        
    cam = cv2.VideoCapture(video_path)
    if not cam.isOpened():
        print(f"Error: Could not open {video_path}")
        return
        
    fps = cam.get(cv2.CAP_PROP_FPS)
    hop_interval = max(1, int(fps / frames_per_second))
    
    current_frame = 0
    saved_count = 0
    
    while True:
        ret, frame = cam.read()
        if not ret:
            break
            
        if current_frame % hop_interval == 0:
            name = os.path.join(output_folder, f"{video_name}_frame_{saved_count:04d}.jpg")
            cv2.imwrite(name, frame)
            saved_count += 1
            
        current_frame += 1
        
    cam.release()
    print(f"Done! Saved {saved_count} frames from [{video_name}] to {output_folder}")


output_dir = r"D:\00_Main\Dataset\1_Raw_Dataset\mini gurken"

extract_frames_smart(r"D:\00_Main0_Raw_Videos\Mini Gurken.mp4", output_dir, frames_per_second=20)
#extract_frames_smart(r"D:\00_Main0_Raw_Videos\zitronen2.mp4", output_dir, frames_per_second=7)
#extract_frames_smart(r"D:\00_Main0_Raw_Videos\zitronen3.mp4", output_dir, frames_per_second=7)

#many video can be extracted at teh same time 