import os
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from xgboost import XGBClassifier
from sklearn.metrics import accuracy_score, roc_auc_score
import joblib

def load_data(base_path):
    demographic = pd.read_csv(os.path.join(base_path, 'demographic.csv'))
    labs = pd.read_csv(os.path.join(base_path, 'labs.csv'))
    examination = pd.read_csv(os.path.join(base_path, 'examination.csv'))
    
    # Merge datasets on SEQN
    df = demographic.merge(labs, on='SEQN', how='inner').merge(examination, on='SEQN', how='inner')
    return df

def feature_engineering(df):
    # Example features (using common NHANES variables)
    # Note: Variable names like 'LBXGLU' (Fasting Glucose) depend on the exact NHANES cycle
    
    features = []
    # If standard names exist
    if 'LBXGLU' in df.columns: features.append('LBXGLU') # Fasting Glucose
    if 'BMXBMI' in df.columns: features.append('BMXBMI') # BMI
    if 'RIDAGEYR' in df.columns: features.append('RIDAGEYR') # Age
    
    if not features:
        # Fallback if names are different
        numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
        features = [c for c in numeric_cols if c != 'SEQN'][:10]
        
    X = df[features].fillna(df[features].median())
    
    # Dummy target: High Glucose (e.g. > 100 mg/dL)
    if 'LBXGLU' in df.columns:
        y = (X['LBXGLU'] > 100).astype(int)
    else:
        # Dummy target if variable not found
        y = np.random.randint(0, 2, size=len(X))
        
    return X, y

def train():
    base_path = os.path.join(os.path.dirname(__file__), "../../../../data/nhanes")
    df = load_data(base_path)
    
    X, y = feature_engineering(df)
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    model = XGBClassifier(use_label_encoder=False, eval_metric='logloss')
    print("Training XGBoost...")
    model.fit(X_train, y_train)
    
    preds = model.predict(X_test)
    probs = model.predict_proba(X_test)[:, 1]
    
    print(f"Accuracy: {accuracy_score(y_test, preds):.4f}")
    print(f"ROC-AUC: {roc_auc_score(y_test, probs):.4f}")
    
    print("Saving model...")
    os.makedirs(os.path.join(os.path.dirname(__file__), "weights"), exist_ok=True)
    joblib.dump(model, os.path.join(os.path.dirname(__file__), "weights", "xgboost.pkl"))

if __name__ == "__main__":
    train()
