from moviepy.editor import VideoFileClip, AudioFileClip  

# ✅ Paths (Update if yours are different)
video_path = "final_render/generated_video.mp4"
audio_path = "final_render/story_voice.mp3"
output_path = "final_render/final_animated_story.mp4"

try:
    print("🔄 Loading video and audio...")
    video_clip = VideoFileClip(video_path)
    audio_clip = AudioFileClip(audio_path)

    # 🔁 Match audio to video duration
    if audio_clip.duration < video_clip.duration:
        audio_clip = audio_clip.fx(lambda clip: clip.set_duration(video_clip.duration))
    else:
        audio_clip = audio_clip.subclip(0, video_clip.duration)

    print("🎬 Merging video and audio...")
    final_clip = video_clip.set_audio(audio_clip)

    print("💾 Saving final video...")
    final_clip.write_videofile(output_path, codec="libx264", audio_codec="aac")

    print(f"✅ Final cinematic story saved at: {output_path}")

except Exception as e:
    print(f"❌ Error: {e}")
