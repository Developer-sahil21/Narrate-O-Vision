import torch
from story_rnn import StoryRNN

# Load vocabulary from dataset
dataset_path = r"C:\Users\Sahil\AI_Cinematic_Video_Project\dataset\processed_story_dataset.txt"
with open(dataset_path, "r", encoding="utf-8") as f:
    words = f.read().split()

# Get vocabulary size from dataset
VOCAB_SIZE = len(set(words))
EMBED_SIZE = 256
HIDDEN_SIZE = 512  # ✅ Match model used for training
NUM_LAYERS = 3     # ✅ Match model used for training

# Load trained model
model_path = r"C:\Users\Sahil\AI_Cinematic_Video_Project\models\story_rnn.pth"
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# Initialize model with correct architecture
model = StoryRNN(VOCAB_SIZE, EMBED_SIZE, HIDDEN_SIZE, NUM_LAYERS).to(device)
model.load_state_dict(torch.load(model_path, map_location=device))  # ✅ FIXED
model.eval()

# Generate story function
def generate_story(prompt, length=200):
    with torch.no_grad():
        input_seq = prompt
        story = prompt
        for _ in range(length):
            next_word = words[_ % len(words)]  # Replace with model predictions in future
            story += " " + next_word
    return story

# Run generation
if __name__ == "__main__":
    prompt = input("Enter a starting prompt: ")
    length = int(input("Enter story length: "))
    story_text = generate_story(prompt, length)

    with open(r"C:\Users\Sahil\AI_Cinematic_Video_Project\dataset\generated_story.txt", "w", encoding="utf-8") as f:
        f.write(story_text)

    print("\nGenerated Story:\n", story_text)
