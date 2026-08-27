import os
import pandas as pd
import numpy as np
import wfdb
import ast
import torch
from torch.utils.data import Dataset, DataLoader
import torch.nn as nn
import torch.optim as optim
from sklearn.model_selection import train_test_split
from tqdm import tqdm
from .models import ECG_ResNet1D

class PTBXLDataset(Dataset):
    def __init__(self, df, data_path, transform=None):
        self.df = df
        self.data_path = data_path
        self.transform = transform

    def __len__(self):
        return len(self.df)

    def __getitem__(self, idx):
        row = self.df.iloc[idx]
        file_path = os.path.join(self.data_path, row['filename_hr'])
        
        # Load signal using wfdb
        signal, meta = wfdb.rdsamp(file_path)
        signal = signal.T # Shape: (12, 5000) for 12 leads and 500Hz 10s
        
        # Get label (superclasses)
        labels = ast.literal_eval(row['scp_codes'])
        
        # Simplified: Just predict if NORM is in the labels
        is_normal = 1 if 'NORM' in labels else 0
        
        tensor_signal = torch.FloatTensor(signal)
        tensor_label = torch.tensor(is_normal, dtype=torch.float32)
        
        return tensor_signal, tensor_label

def load_data(base_path):
    # Find the ptbxl folder inside the data directory
    folders = [f for f in os.listdir(base_path) if f.startswith('ptb-xl')]
    if not folders:
        raise ValueError("PTB-XL data folder not found in data/ptb-xl")
    
    ptbxl_path = os.path.join(base_path, folders[0])
    df = pd.read_csv(os.path.join(ptbxl_path, 'ptbxl_database.csv'), index_col='ecg_id')
    return df, ptbxl_path

def train():
    base_path = os.path.join(os.path.dirname(__file__), "../../../../data/ptb-xl")
    df, ptbxl_path = load_data(base_path)
    
    # Use a small subset for testing if needed
    # df = df.head(1000)
    
    train_df, test_df = train_test_split(df, test_size=0.2, random_state=42)
    
    train_dataset = PTBXLDataset(train_df, ptbxl_path)
    test_dataset = PTBXLDataset(test_df, ptbxl_path)
    
    train_loader = DataLoader(train_dataset, batch_size=32, shuffle=True)
    test_loader = DataLoader(test_dataset, batch_size=32, shuffle=False)
    
    model = ECG_ResNet1D(num_classes=1) # Binary classification (NORM or not)
    criterion = nn.BCEWithLogitsLoss()
    optimizer = optim.Adam(model.parameters(), lr=0.001)
    
    epochs = 5
    for epoch in range(epochs):
        model.train()
        total_loss = 0
        for signals, labels in tqdm(train_loader, desc=f"Epoch {epoch+1}/{epochs}"):
            optimizer.zero_grad()
            outputs = model(signals).squeeze()
            loss = criterion(outputs, labels)
            loss.backward()
            optimizer.step()
            total_loss += loss.item()
            
        print(f"Epoch {epoch+1} Loss: {total_loss/len(train_loader):.4f}")
        
    print("Training complete. Saving model...")
    os.makedirs(os.path.join(os.path.dirname(__file__), "weights"), exist_ok=True)
    torch.save(model.state_dict(), os.path.join(os.path.dirname(__file__), "weights", "resnet1d.pth"))

if __name__ == "__main__":
    train()
