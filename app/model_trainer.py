"""
Model Training Module
Trains multiple classification models for placement prediction
"""

import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (accuracy_score, precision_score, recall_score, 
                             f1_score, confusion_matrix, classification_report)
import pickle
import warnings
warnings.filterwarnings('ignore')


class ModelTrainer:
    """
    Handles training and evaluation of multiple classification models
    """
    
    def __init__(self):
        """Initialize the model trainer"""
        self.models = {}
        self.results = {}
        self.best_model = None
        self.best_model_name = None
    
    def train_logistic_regression(self, X_train, y_train):
        """
        Train Logistic Regression Model
        
        Args:
            X_train: Training features
            y_train: Training labels
        
        Returns:
            Trained model
        """
        print("\n" + "="*60)
        print("TRAINING: LOGISTIC REGRESSION")
        print("="*60)
        
        # Initialize and train
        lr_model = LogisticRegression(
            random_state=42,
            max_iter=1000,
            solver='lbfgs'
        )
        lr_model.fit(X_train, y_train)
        
        print("✓ Model trained successfully")
        print(f"  Number of features: {X_train.shape[1]}")
        print(f"  Training samples: {X_train.shape[0]}")
        
        self.models['Logistic Regression'] = lr_model
        return lr_model
    
    def train_decision_tree(self, X_train, y_train):
        """
        Train Decision Tree Classifier
        
        Args:
            X_train: Training features
            y_train: Training labels
        
        Returns:
            Trained model
        """
        print("\n" + "="*60)
        print("TRAINING: DECISION TREE")
        print("="*60)
        
        # Initialize and train
        dt_model = DecisionTreeClassifier(
            random_state=42,
            max_depth=10,
            min_samples_split=5,
            min_samples_leaf=2
        )
        dt_model.fit(X_train, y_train)
        
        print("✓ Model trained successfully")
        print(f"  Tree depth: {dt_model.get_depth()}")
        print(f"  Number of leaves: {dt_model.get_n_leaves()}")
        print(f"  Feature importance available: Yes")
        
        self.models['Decision Tree'] = dt_model
        return dt_model
    
    def train_random_forest(self, X_train, y_train):
        """
        Train Random Forest Classifier
        
        Args:
            X_train: Training features
            y_train: Training labels
        
        Returns:
            Trained model
        """
        print("\n" + "="*60)
        print("TRAINING: RANDOM FOREST")
        print("="*60)
        
        # Initialize and train
        rf_model = RandomForestClassifier(
            n_estimators=100,
            random_state=42,
            max_depth=15,
            min_samples_split=5,
            min_samples_leaf=2,
            n_jobs=-1
        )
        rf_model.fit(X_train, y_train)
        
        print("✓ Model trained successfully")
        print(f"  Number of trees: {rf_model.n_estimators}")
        print(f"  Max depth: {rf_model.max_depth}")
        print(f"  Feature importance available: Yes")
        
        self.models['Random Forest'] = rf_model
        return rf_model
    
    def evaluate_model(self, model_name, model, X_test, y_test):
        """
        Evaluate a model on test data
        
        Args:
            model_name (str): Name of the model
            model: Trained model
            X_test: Test features
            y_test: Test labels
        
        Returns:
            dict: Evaluation metrics
        """
        # Make predictions
        y_pred = model.predict(X_test)
        
        # Calculate metrics
        accuracy = accuracy_score(y_test, y_pred)
        precision = precision_score(y_test, y_pred)
        recall = recall_score(y_test, y_pred)
        f1 = f1_score(y_test, y_pred)
        
        # Confusion matrix
        cm = confusion_matrix(y_test, y_pred)
        tn, fp, fn, tp = cm.ravel()
        
        # Calculate additional metrics
        specificity = tn / (tn + fp) if (tn + fp) > 0 else 0
        sensitivity = tp / (tp + fn) if (tp + fn) > 0 else 0
        
        # Store results
        results = {
            'accuracy': accuracy,
            'precision': precision,
            'recall': recall,
            'f1_score': f1,
            'specificity': specificity,
            'sensitivity': sensitivity,
            'confusion_matrix': cm,
            'predictions': y_pred,
            'y_test': y_test
        }
        
        self.results[model_name] = results
        
        return results
    
    def print_evaluation_report(self, model_name, results):
        """
        Print detailed evaluation report for a model
        
        Args:
            model_name (str): Name of the model
            results (dict): Evaluation results
        """
        print(f"\n{'='*60}")
        print(f"EVALUATION REPORT: {model_name.upper()}")
        print(f"{'='*60}")
        
        print("\nPerformance Metrics:")
        print(f"  Accuracy:       {results['accuracy']:.4f} ({results['accuracy']*100:.2f}%)")
        print(f"  Precision:      {results['precision']:.4f}")
        print(f"  Recall:         {results['recall']:.4f}")
        print(f"  F1-Score:       {results['f1_score']:.4f}")
        print(f"  Specificity:    {results['specificity']:.4f}")
        print(f"  Sensitivity:    {results['sensitivity']:.4f}")
        
        # Confusion Matrix
        cm = results['confusion_matrix']
        print("\nConfusion Matrix:")
        print(f"  True Negatives:  {cm[0, 0]:4d}  |  False Positives: {cm[0, 1]:4d}")
        print(f"  False Negatives: {cm[1, 0]:4d}  |  True Positives:  {cm[1, 1]:4d}")
        
        # Classification Report
        print("\nDetailed Classification Report:")
        print(classification_report(
            results['y_test'],
            results['predictions'],
            target_names=['Not Placed', 'Placed']
        ))
    
    def compare_models(self):
        """
        Compare all trained models and display comparative analysis
        """
        print("\n" + "="*60)
        print("MODEL COMPARISON")
        print("="*60)
        
        if not self.results:
            print("No models evaluated yet!")
            return
        
        # Create comparison dataframe
        comparison_df = pd.DataFrame({
            'Model': list(self.results.keys()),
            'Accuracy': [self.results[m]['accuracy'] for m in self.results.keys()],
            'Precision': [self.results[m]['precision'] for m in self.results.keys()],
            'Recall': [self.results[m]['recall'] for m in self.results.keys()],
            'F1-Score': [self.results[m]['f1_score'] for m in self.results.keys()],
            'Specificity': [self.results[m]['specificity'] for m in self.results.keys()],
            'Sensitivity': [self.results[m]['sensitivity'] for m in self.results.keys()]
        })
        
        # Sort by accuracy
        comparison_df = comparison_df.sort_values('Accuracy', ascending=False)
        
        print("\nMetrics Comparison (sorted by Accuracy):")
        print(comparison_df.to_string(index=False))
        
        # Find best model
        best_idx = comparison_df['Accuracy'].idxmax()
        self.best_model_name = comparison_df.loc[best_idx, 'Model']
        self.best_model = self.models[self.best_model_name]
        
        print(f"\n✓ Best Model: {self.best_model_name}")
        print(f"  Accuracy: {comparison_df.loc[best_idx, 'Accuracy']:.4f}")
        
        return comparison_df
    
    def get_feature_importance(self, feature_names):
        """
        Get feature importance for models that support it
        
        Args:
            feature_names (list): Names of features
        """
        print("\n" + "="*60)
        print("FEATURE IMPORTANCE ANALYSIS")
        print("="*60)
        
        # Decision Tree Feature Importance
        if 'Decision Tree' in self.models:
            print("\nDecision Tree - Top Features:")
            dt_importance = self.models['Decision Tree'].feature_importances_
            dt_importance_df = pd.DataFrame({
                'Feature': feature_names,
                'Importance': dt_importance
            }).sort_values('Importance', ascending=False)
            
            print(dt_importance_df.head(10).to_string(index=False))
        
        # Random Forest Feature Importance
        if 'Random Forest' in self.models:
            print("\nRandom Forest - Top Features:")
            rf_importance = self.models['Random Forest'].feature_importances_
            rf_importance_df = pd.DataFrame({
                'Feature': feature_names,
                'Importance': rf_importance
            }).sort_values('Importance', ascending=False)
            
            print(rf_importance_df.head(10).to_string(index=False))
    
    def save_model(self, model_name, filepath):
        """
        Save trained model to file using pickle
        
        Args:
            model_name (str): Name of the model to save
            filepath (str): Path to save the model
        """
        if model_name not in self.models:
            print(f"✗ Model '{model_name}' not found!")
            return False
        
        try:
            with open(filepath, 'wb') as f:
                pickle.dump(self.models[model_name], f)
            print(f"✓ Model saved: {filepath}")
            return True
        except Exception as e:
            print(f"✗ Error saving model: {str(e)}")
            return False
    
    def load_model(self, filepath):
        """
        Load a trained model from file
        
        Args:
            filepath (str): Path to the model file
        
        Returns:
            Loaded model
        """
        try:
            with open(filepath, 'rb') as f:
                model = pickle.load(f)
            print(f"✓ Model loaded: {filepath}")
            return model
        except Exception as e:
            print(f"✗ Error loading model: {str(e)}")
            return None
    
    def save_best_model(self, filepath):
        """Save the best performing model"""
        if self.best_model is None:
            print("✗ No best model selected yet!")
            return False
        
        return self.save_model(self.best_model_name, filepath)
    
    def train_all_models(self, X_train, y_train, X_test, y_test):
        """
        Train all models and evaluate them
        
        Args:
            X_train: Training features
            y_train: Training labels
            X_test: Test features
            y_test: Test labels
        
        Returns:
            dict: Comparison dataframe
        """
        print("\n" + "="*60)
        print("TRAINING ALL MODELS")
        print("="*60)
        
        # Train all models
        self.train_logistic_regression(X_train, y_train)
        self.train_decision_tree(X_train, y_train)
        self.train_random_forest(X_train, y_train)
        
        # Evaluate all models
        print("\n" + "="*60)
        print("EVALUATING ALL MODELS")
        print("="*60)
        
        for model_name, model in self.models.items():
            results = self.evaluate_model(model_name, model, X_test, y_test)
            self.print_evaluation_report(model_name, results)
        
        # Compare models
        comparison_df = self.compare_models()
        
        return comparison_df


# Usage Example
if __name__ == "__main__":
    from app.preprocessing import DataPreprocessor
    
    # Load and preprocess data
    preprocessor = DataPreprocessor('data/placement_data.csv')
    X_train, X_test, y_train, y_test = preprocessor.run_full_pipeline()
    
    # Train models
    trainer = ModelTrainer()
    trainer.train_all_models(X_train, y_train, X_test, y_test)
    
    # Get feature importance
    trainer.get_feature_importance(X_train.columns.tolist())
    
    # Save best model
    trainer.save_best_model('models/best_model.pkl')
    
    print("\n" + "="*60)
    print("✓ MODEL TRAINING COMPLETED")
    print("="*60)
