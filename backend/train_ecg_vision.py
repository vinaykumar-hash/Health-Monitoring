import os
import time
import torch
import torch.nn as nn
import torch.optim as optim
from torchvision import datasets, models, transforms
from torch.utils.data import DataLoader

# Configuration
DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "")
TRAIN_DIR = os.path.join(DATA_DIR, "train")
TEST_DIR = os.path.join(DATA_DIR, "test")
WEIGHTS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "app", "ml", "ecg", "weights")
os.makedirs(WEIGHTS_DIR, exist_ok=True)
WEIGHTS_PATH = os.path.join(WEIGHTS_DIR, "resnet50_vision.pth")

BATCH_SIZE = 16
NUM_EPOCHS = 20 # Running for 1 epoch for MVP proof of concept
NUM_CLASSES = 4

# Device configuration
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print(f"Using device: {device}")

# Data augmentation and normalization for training
# Just normalization for validation
data_transforms = {
    'train': transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.RandomHorizontalFlip(),
        transforms.RandomRotation(10),
        transforms.ToTensor(),
        transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
    ]),
    'test': transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.ToTensor(),
        transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
    ]),
}

def train_model():
    print("Loading datasets...")
    image_datasets = {
        'train': datasets.ImageFolder(TRAIN_DIR, data_transforms['train']),
        'test': datasets.ImageFolder(TEST_DIR, data_transforms['test'])
    }
    
    dataloaders = {
        'train': DataLoader(image_datasets['train'], batch_size=BATCH_SIZE, shuffle=True, num_workers=0),
        'test': DataLoader(image_datasets['test'], batch_size=BATCH_SIZE, shuffle=False, num_workers=0)
    }
    
    dataset_sizes = {x: len(image_datasets[x]) for x in ['train', 'test']}
    class_names = image_datasets['train'].classes
    
    print(f"Classes: {class_names}")
    print(f"Training images: {dataset_sizes['train']}")
    print(f"Testing images: {dataset_sizes['test']}")
    
    # Save class names mapping for the agent to use later
    with open(os.path.join(WEIGHTS_DIR, "classes.txt"), "w") as f:
        for c in class_names:
            f.write(c + "\n")

    # Load pre-trained ResNet50
    print("Loading ResNet50...")
    model = models.resnet50(pretrained=True)
    
    # Modify final layer for 4 classes
    num_ftrs = model.fc.in_features
    model.fc = nn.Linear(num_ftrs, NUM_CLASSES)
    model = model.to(device)

    criterion = nn.CrossEntropyLoss()
    optimizer = optim.Adam(model.parameters(), lr=0.001)

    print("Starting training...")
    since = time.time()
    
    # To speed up this MVP test, we will only train on 10 batches.
    # In production, you would iterate over the full dataloader.
    MAX_BATCHES = 10 

    for epoch in range(NUM_EPOCHS):
        print(f'Epoch {epoch}/{NUM_EPOCHS - 1}')
        print('-' * 10)

        for phase in ['train', 'test']:
            if phase == 'train':
                model.train()
            else:
                model.eval()

            running_loss = 0.0
            running_corrects = 0
            batch_count = 0

            for inputs, labels in dataloaders[phase]:
                inputs = inputs.to(device)
                labels = labels.to(device)

                optimizer.zero_grad()

                with torch.set_grad_enabled(phase == 'train'):
                    outputs = model(inputs)
                    _, preds = torch.max(outputs, 1)
                    loss = criterion(outputs, labels)

                    if phase == 'train':
                        loss.backward()
                        optimizer.step()

                running_loss += loss.item() * inputs.size(0)
                running_corrects += torch.sum(preds == labels.data)
                
                batch_count += 1
                if batch_count % 5 == 0:
                    print(f"[{phase}] Batch {batch_count} - Loss: {loss.item():.4f}")
                    
                # if batch_count >= MAX_BATCHES:
                #     break

            # Calculate accuracy over the processed batches
            processed_size = batch_count * BATCH_SIZE
            epoch_loss = running_loss / processed_size
            epoch_acc = running_corrects.double() / processed_size

            print(f'{phase} Loss: {epoch_loss:.4f} Acc: {epoch_acc:.4f}')

    time_elapsed = time.time() - since
    print(f'Training complete in {time_elapsed // 60:.0f}m {time_elapsed % 60:.0f}s')

    # Save weights
    torch.save(model.state_dict(), WEIGHTS_PATH)
    print(f"Saved weights to {WEIGHTS_PATH}")

if __name__ == '__main__':
    train_model()
