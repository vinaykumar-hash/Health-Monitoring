import os
import torch
import torchvision.models as models
import torchvision.transforms as transforms
from PIL import Image

class ECGVisionAgent:
    """Real ECG Image Vision Agent using ResNet50."""
    
    def __init__(self):
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        self.weights_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "ml", "ecg", "weights")
        self.weights_path = os.path.join(self.weights_dir, "resnet50_vision.pth")
        self.classes_path = os.path.join(self.weights_dir, "classes.txt")
        
        self.model = None
        self.class_names = []
        
        # Load classes if available
        if os.path.exists(self.classes_path):
            with open(self.classes_path, "r") as f:
                self.class_names = [line.strip() for line in f.readlines()]
        else:
            self.class_names = [
                'ECG Images of Myocardial Infarction Patients (240x12=2880)',
                'ECG Images of Patient that have abnormal heartbeat (233x12=2796)',
                'ECG Images of Patient that have History of MI (172x12=2064)',
                'Normal Person ECG Images (284x12=3408)'
            ]
            
        num_classes = len(self.class_names)
        
        # Load a ResNet50 Architecture
        try:
            self.model = models.resnet50(pretrained=False)
            num_ftrs = self.model.fc.in_features
            self.model.fc = torch.nn.Linear(num_ftrs, num_classes)
            
            if os.path.exists(self.weights_path):
                self.model.load_state_dict(torch.load(self.weights_path, map_location=self.device))
                print(f"Successfully loaded trained weights from {self.weights_path}")
            else:
                print(f"Warning: No weights found at {self.weights_path}. Model will output random predictions.")
                
            self.model.to(self.device)
            self.model.eval()
        except Exception as e:
            print(f"Failed to load ResNet50 model: {e}")
            self.model = None
        
        # Standard ImageNet transforms
        self.transform = transforms.Compose([
            transforms.Resize((224, 224)),
            transforms.ToTensor(),
            transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
        ])

    def analyze(self, image_path: str) -> dict:
        """
        Analyze an ECG image to detect visual abnormalities.
        """
        if self.model is None:
            return {
                "predicted_class": "ERROR",
                "confidence": 0.0,
                "abnormalities": [],
                "note": "Vision analysis failed: Model could not be loaded."
            }
            
        try:
            image = Image.open(image_path).convert('RGB')
            tensor = self.transform(image).unsqueeze(0).to(self.device)
            
            with torch.no_grad():
                outputs = self.model(tensor)
                probabilities = torch.nn.functional.softmax(outputs, dim=1)[0]
                confidence, predicted_idx = torch.max(probabilities, 0)
                
            predicted_class_name = self.class_names[predicted_idx.item()]
            conf = confidence.item()
            
            is_normal = "Normal Person" in predicted_class_name
            predicted_class = "NORM" if is_normal else "ABNORMAL"
            
            abnormalities = []
            if not is_normal:
                # Add the specific class name as the finding
                abnormalities.append(f"Visual pattern matches: {predicted_class_name.split(' (')[0]}")
                
                # Add some contextual clinical correlations based on the class
                if "Myocardial Infarction" in predicted_class_name:
                    abnormalities.append("Possible ST-segment elevation or pathological Q waves.")
                elif "abnormal heartbeat" in predicted_class_name:
                    abnormalities.append("Arrhythmia detected. Irregular R-R intervals.")

            return {
                "predicted_class": predicted_class,
                "confidence": round(conf, 4),
                "abnormalities": abnormalities,
                "note": "ResNet50 Vision Model inference."
            }

        except Exception as e:
            return {
                "predicted_class": "ERROR",
                "confidence": 0.0,
                "abnormalities": [],
                "note": f"Vision analysis failed: {str(e)}"
            }

ecg_vision_agent = ECGVisionAgent()
