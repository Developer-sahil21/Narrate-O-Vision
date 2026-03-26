import torch
import os
from diffusers import StableDiffusionPipeline

# ✅ Load Stable Diffusion Model
pipe = StableDiffusionPipeline.from_pretrained("CompVis/stable-diffusion-v1-4")
pipe.to("cuda" if torch.cuda.is_available() else "cpu")

# ✅ Load AI-generated story
story_path = r"C:\Users\Sahil\AI_Cinematic_Video_Project\dataset\generated_story.txt"
with open(story_path, "r", encoding="utf-8") as f:
    story_text = f.read()

# ✅ Split the story into multiple scenes
scenes = story_text.split(". ")
output_folder = r"C:\Users\Sahil\AI_Cinematic_Video_Project\final_render"
os.makedirs(output_folder, exist_ok=True)

# ✅ Generate images for each scene
for i, scene in enumerate(scenes[:18]): 
    if len(scene.strip()) == 0:
        continue

    scene_prompt = scene + ", ultra-realistic, cinematic lighting"
    image = pipe(scene_prompt).images[0]

    output_path = os.path.join(output_folder, f"scene_{i+1}.png")
    image.save(output_path)

    print(f"✅ AI Image {i+1} saved at: {output_path}")
