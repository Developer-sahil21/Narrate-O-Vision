import os
import torch
import torch.nn as nn
import torch.optim as optim 
from torch.utils.data import Dataset, DataLoader

#  Check for GPU
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print(f"Using device: {device}")

#  Hyperparameters
EMBED_SIZE = 256
HIDDEN_SIZE = 512 
NUM_LAYERS = 3
BATCH_SIZE = 32  
EPOCHS = 50  
LEARNING_RATE = 0.001
SEQ_LENGTH = 100 

#  Load Dataset
def load_dataset(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        text = f.read()
    words = text.split()
    return words

#  Custom Dataset Class
class StoryDataset(Dataset):
    def __init__(self, data, seq_length):
        self.data = data
        self.seq_length = seq_length

    def __len__(self):
        return len(self.data) - self.seq_length

    def __getitem__(self, index):
        input_seq = self.data[index : index + self.seq_length]
        target_seq = self.data[index + 1 : index + self.seq_length + 1]
        return torch.tensor(input_seq, dtype=torch.long), torch.tensor(target_seq, dtype=torch.long)

#  Define RNN Model
class StoryRNN(nn.Module):
    def __init__(self, vocab_size, embed_size, hidden_size, num_layers):
        super(StoryRNN, self).__init__()
        self.embed = nn.Embedding(vocab_size, embed_size)
        self.rnn = nn.LSTM(embed_size, hidden_size, num_layers, batch_first=True)
        self.fc = nn.Linear(hidden_size, vocab_size)

    def forward(self, x, hidden):
        x = self.embed(x)
        output, hidden = self.rnn(x, hidden)
        output = self.fc(output)
        return output, hidden

#  Ensure This Code Runs Only in Main Process
if __name__ == '__main__':
    dataset_path = r"C:\Users\Sahil\AI_Cinematic_Video_Project\dataset\processed_story_dataset.txt"
    words = load_dataset(dataset_path)

    #  Build Vocabulary
    word2idx = {word: idx for idx, word in enumerate(set(words))}
    idx2word = {idx: word for word, idx in word2idx.items()}
    vocab_size = len(word2idx)

    #  Convert Words to Indices
    data_indices = [word2idx[word] for word in words]

    #  Create DataLoader
    dataset = StoryDataset(data_indices, SEQ_LENGTH)
    dataloader = DataLoader(dataset, batch_size=BATCH_SIZE, shuffle=True, num_workers=0)

    #  Initialize Model & Move to GPU/CPU
    model = StoryRNN(vocab_size, EMBED_SIZE, HIDDEN_SIZE, NUM_LAYERS).to(device)
    criterion = nn.CrossEntropyLoss()
    optimizer = optim.Adam(model.parameters(), lr=LEARNING_RATE)

    #  Training Loop (Now Loads Batches Faster)
    for epoch in range(EPOCHS):
        total_loss = 0

        for input_seq, target_seq in dataloader:
            input_seq, target_seq = input_seq.to(device), target_seq.to(device)

            optimizer.zero_grad()

            #  Dynamically Adjust Hidden State Size
            batch_size = input_seq.shape[0]
            hidden = (
                torch.zeros(NUM_LAYERS, batch_size, HIDDEN_SIZE).to(device),
                torch.zeros(NUM_LAYERS, batch_size, HIDDEN_SIZE).to(device)
            )

            output, hidden = model(input_seq, hidden)
            loss = criterion(output.view(-1, vocab_size), target_seq.view(-1))

            loss.backward()
            optimizer.step()

            total_loss += loss.item()

        print(f"Epoch [{epoch+1}/{EPOCHS}], Loss: {total_loss:.4f}")

    #  Save Trained Model
    model_save_path = r"C:\Users\Sahil\AI_Cinematic_Video_Project\models\story_rnn.pth"
    os.makedirs(os.path.dirname(model_save_path), exist_ok=True)
    torch.save(model.state_dict(), model_save_path)
    print(" Model training complete and saved.")
