from moviepy.editor import *
import os

# ✅ Define paths
output_folder = r"C:\Users\Sahil\AI_Cinematic_Video_Project\final_render"
image_folder = output_folder  # Where AI images are saved
output_video_path = os.path.join(output_folder, "generated_video.mp4")

# ✅ Get all AI-generated images
image_files = sorted([os.path.join(image_folder, f) for f in os.listdir(image_folder) if f.endswith(".png")])

# ✅ Ensure there are images to process
if not image_files:
    raise FileNotFoundError("❌ ERROR: No AI-generated images found in final_render folder!")

# ✅ Create Video Clips for Each Image
video_clips = []
for img in image_files:
    image_clip = ImageClip(img, duration=4)  # Show each image for 4 seconds
    image_clip = image_clip.resize((1280, 720)).fadein(0.5).fadeout(0.5)  # Add fade effect
    video_clips.append(image_clip)

# ✅ Concatenate all video clips
final_video = concatenate_videoclips(video_clips, method="compose")

# ✅ Save the final video
final_video.write_videofile(output_video_path, fps=24, codec="libx264")

print(f"✅ Video saved at: {output_video_path}")
