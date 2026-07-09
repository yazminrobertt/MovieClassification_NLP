import pickle
import os
from flask import current_app

class MovieGenreModel:
    _instance = None
    _model = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def load_model(self):
        """Load the trained model from pickle file"""
        if self._model is None:
            model_path = current_app.config['MODEL_PATH']
            if os.path.exists(model_path):
                with open(model_path, 'rb') as f:
                    self._model = pickle.load(f)
                print(f"✓ Model loaded from {model_path}")
            else:
                print(f"✗ Model not found at {model_path}")
                print("Please run train.py first to create the model.")
        return self._model
    
    def predict(self, text):
        """Predict genre from text"""
        model = self.load_model()
        if model and text:
            return model.predict([text])[0]
        return None