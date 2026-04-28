"""
Data Preprocessing Module
Handles data loading, cleaning, and preparation for ML models
"""

import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.model_selection import train_test_split
import warnings
warnings.filterwarnings('ignore')


class DataPreprocessor:

    def __init__(self, data_path):
        self.data_path = data_path
        self.df = None
        self.scaler = StandardScaler()
        self.label_encoders = {}
        self.feature_names = None
        self.target_name = 'placed'

    # ---------------- LOAD DATA ----------------
    def load_data(self):
        try:
            self.df = pd.read_csv(self.data_path)
            print(f"✓ Data loaded: {self.df.shape}")
            return self.df
        except Exception as e:
            print(f"✗ Error loading file: {e}")
            return None

    # ---------------- DATA CHECK ----------------
    def check_data_quality(self):
        print("\n--- DATA CHECK ---")

        if self.target_name not in self.df.columns:
            raise ValueError("❌ 'placed' column NOT found in dataset")

        print("Missing values:\n", self.df.isnull().sum())
        print("\nDuplicates:", self.df.duplicated().sum())
        print("\nTarget distribution:\n", self.df[self.target_name].value_counts())

    # ---------------- CLEAN ----------------
    def remove_identifiers(self):
        drop_cols = ['roll_number', 'email']
        self.df.drop(columns=[c for c in drop_cols if c in self.df.columns],
                     inplace=True, errors='ignore')

    def handle_missing_values(self):
        for col in self.df.columns:
            if self.df[col].isnull().sum() > 0:
                if self.df[col].dtype in ['int64', 'float64']:
                    self.df[col].fillna(self.df[col].median(), inplace=True)
                else:
                    self.df[col].fillna(self.df[col].mode()[0], inplace=True)

    def remove_duplicates(self):
        self.df.drop_duplicates(inplace=True)

    # ---------------- ENCODING ----------------
    def encode_categorical_features(self):
        print("\nEncoding categorical columns...")

        categorical_cols = self.df.select_dtypes(include=['object']).columns
        categorical_cols = [c for c in categorical_cols if c != self.target_name]

        for col in categorical_cols:
            le = LabelEncoder()
            self.df[col] = le.fit_transform(self.df[col])
            self.label_encoders[col] = le

        # ✅ FIXED HERE
        if len(categorical_cols) > 0:
            print(f"✓ Encoded {len(categorical_cols)} categorical features")

    # ---------------- FEATURE ENGINEERING ----------------
    def feature_engineering(self):

        if all(col in self.df.columns for col in ['cgpa']):
            self.df['cgpa_scaled'] = self.df['cgpa'] / 10

        if all(col in self.df.columns for col in ['internships', 'projects']):
            self.df['experience_score'] = (
                self.df['internships'] * 2 + self.df['projects']
            )
    
    

    # ---------------- SCALING ----------------
    def scale_features(self):
        numeric_cols = self.df.select_dtypes(include=[np.number]).columns
        numeric_cols = [c for c in numeric_cols if c != self.target_name]

        self.df[numeric_cols] = self.scaler.fit_transform(self.df[numeric_cols])
        print("✓ Features scaled")

    # ---------------- SPLIT ----------------
    def split_data(self):

        X = self.df.drop(columns=[self.target_name])   # ✅ DataFrame
        y = self.df[self.target_name]                  # ✅ Series

        self.feature_names = X.columns.tolist()

        return train_test_split(X, y, test_size=0.2, random_state=42)
    
        # ---------------- NEW DATA PREPROCESSING ----------------
    def preprocess_new_data(self, new_data):
        df = new_data.copy()

        # Remove unwanted columns
        df = df.drop(columns=[col for col in ['roll_number', 'email'] if col in df.columns], errors='ignore')

        # Handle missing values
        for col in df.columns:
            if df[col].isnull().sum() > 0:
                if df[col].dtype in ['int64', 'float64']:
                    df[col].fillna(df[col].median(), inplace=True)
                else:
                    df[col].fillna(df[col].mode()[0], inplace=True)

        # Encode categorical features
        for col, encoder in self.label_encoders.items():
            if col in df.columns:
                df[col] = encoder.transform(df[col])

        # Feature engineering
        if 'cgpa' in df.columns:
            df['cgpa_scaled'] = df['cgpa'] / 10

        if all(col in df.columns for col in ['internships', 'projects']):
            df['experience_score'] = df['internships'] * 2 + df['projects']

        # Ensure all training features exist
        for col in self.feature_names:
            if col not in df.columns:
                df[col] = 0

        # Match training order
        df = df[self.feature_names]

        # Scale
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        df[numeric_cols] = self.scaler.transform(df[numeric_cols])

        return df

    # ---------------- PIPELINE ----------------
    def run_full_pipeline(self):

        print("\n🚀 Starting preprocessing pipeline...")

        self.load_data()
        self.check_data_quality()

        self.remove_identifiers()
        self.handle_missing_values()
        self.remove_duplicates()

        self.encode_categorical_features()
        self.feature_engineering()
        self.scale_features()

        X_train, X_test, y_train, y_test = self.split_data()

        print("✅ Pipeline completed")

        return X_train, X_test, y_train, y_test


# ---------------- RUN ----------------
if __name__ == "__main__":
    dp = DataPreprocessor("placement_data.csv")
    X_train, X_test, y_train, y_test = dp.run_full_pipeline()

    print("\nTrain shape:", X_train.shape)
    print("Test shape:", X_test.shape)