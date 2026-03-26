import os
from elevenlabs.client import ElevenLabs

# ✅ Set API Key (Replace with your actual ElevenLabs API key)
ELEVENLABS_API_KEY = "sk_beba019949ab6c5b8f25bb3c79b7042fc1a48c538a6b893e"

# ✅ Initialize ElevenLabs Client
client = ElevenLabs(api_key=ELEVENLABS_API_KEY)

# ✅ Load AI-generated story
story_path = r"C:\Users\Sahil\AI_Cinematic_Video_Project\dataset\generated_story.txt"
with open(story_path, "r", encoding="utf-8") as f:
    story_text = f.read()

# ✅ Select a valid voice (Check ElevenLabs API for available voices)
voice_id = "EXAVITQu4vr4xnSDxMaL"  

# ✅ Generate AI Voice Narration
audio_stream = client.text_to_speech.convert(
    voice_id=voice_id,
    text=story_text,
    model_id="eleven_monolingual_v1"
)

# ✅ Convert Generator to Bytes
audio_bytes = b"".join(audio_stream)

# ✅ Save AI Voice File
output_audio_path = r"C:\Users\Sahil\AI_Cinematic_Video_Project\final_render\story_voice.mp3"
with open(output_audio_path, "wb") as f:
    f.write(audio_bytes)

print(f"✅ AI Voice-over saved at: {output_audio_path}")
