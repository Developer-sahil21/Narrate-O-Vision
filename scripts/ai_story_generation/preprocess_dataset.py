import re

# Load raw dataset
with open(r"C:\Users\Sahil\AI_Cinematic_Video_Project\dataset\raw_story_dataset.txt", "r", encoding="utf-8") as f:
    text = f.read()

# Remove unwanted characters, numbers, and symbols
text = re.sub(r"[^a-zA-Z0-9\s.,!?']", " ", text)  # Keep letters, numbers, basic punctuation
text = re.sub(r"\s+", " ", text)  # Remove multiple spaces
text = text.lower()  # Convert to lowercase

# Save cleaned text
with open(r"C:\Users\Sahil\AI_Cinematic_Video_Project\dataset\processed_story_dataset.txt", "w", encoding="utf-8") as f:
    f.write(text)

print("✅ Dataset preprocessing complete! Saved as processed_story_dataset.txt")
