"""
AI-Based Placement Prediction and Career Guidance System
Source Package

Contains modules for:
- Data preprocessing
- Model training
- Career recommendations
"""

__version__ = "1.0.0"
__author__ = "Your Name"
__date__ = "2024"

from ..app.preprocessing import DataPreprocessor
from ..app.model_trainer import ModelTrainer
from ..app.career_advisor import CareerAdvisor

__all__ = [
    'DataPreprocessor',
    'ModelTrainer',
    'CareerAdvisor'
]
