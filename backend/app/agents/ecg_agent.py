import os
import torch
import numpy as np
from app.ml.ecg.models import ECG_ResNet1D


class ECGAgent:
    """Real ECG agent that loads the trained ResNet1D model and runs inference."""

    def __init__(self):
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        self.model = ECG_ResNet1D(num_classes=1)
        weights_path = os.path.join(os.path.dirname(__file__), "../ml/ecg/weights/resnet1d.pth")

        if os.path.exists(weights_path):
            self.model.load_state_dict(torch.load(weights_path, map_location=self.device))
            self.model_loaded = True
        else:
            self.model_loaded = False

        self.model.to(self.device)
        self.model.eval()

    def analyze(self, ecg_signal: np.ndarray) -> dict:
        """
        Analyze a 12-lead ECG signal.

        Args:
            ecg_signal: numpy array of shape (12, signal_length).
                        For PTB-XL at 500Hz, signal_length = 5000.

        Returns:
            dict with predicted_class, confidence, and abnormalities.
        """
        if not self.model_loaded:
            return {
                "predicted_class": "UNKNOWN",
                "confidence": 0.0,
                "abnormalities": [],
                "error": "Model weights not found. Train the model first.",
            }

        try:
            # Ensure shape is (1, 12, signal_length) for batch dimension
            if ecg_signal.ndim == 2:
                ecg_signal = ecg_signal[np.newaxis, :]

            tensor_signal = torch.FloatTensor(ecg_signal).to(self.device)

            with torch.no_grad():
                output = self.model(tensor_signal)
                probability = torch.sigmoid(output).item()

            # Binary classification: NORM vs ABNORMAL
            predicted_class = "NORM" if probability < 0.5 else "ABNORMAL"
            confidence = 1.0 - probability if predicted_class == "NORM" else probability

            abnormalities = []
            if predicted_class == "ABNORMAL":
                abnormalities = self._interpret_abnormality(confidence)

            return {
                "predicted_class": predicted_class,
                "confidence": round(confidence, 4),
                "abnormalities": abnormalities,
                "raw_probability": round(probability, 4),
            }

        except Exception as e:
            return {
                "predicted_class": "ERROR",
                "confidence": 0.0,
                "abnormalities": [],
                "error": str(e),
            }

    def _interpret_abnormality(self, confidence: float) -> list:
        """Generate human-readable abnormality descriptions based on confidence."""
        findings = []
        if confidence > 0.9:
            findings.append("High-confidence ECG abnormality detected — immediate cardiology review recommended.")
        elif confidence > 0.7:
            findings.append("Moderate-confidence ECG abnormality detected — clinical correlation advised.")
        else:
            findings.append("Low-confidence ECG abnormality detected — may be artifact or borderline finding.")
        return findings


# Singleton instance
ecg_agent = ECGAgent()
