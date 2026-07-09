import pandas as pd
import pickle
import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
from sklearn.model_selection import cross_val_score
import numpy as np

def train_model():
    """Train and save the movie genre classification model"""
    
    # Paths
    data_path = os.path.join('data', 'train_data.txt')
    model_dir = 'models'
    model_path = os.path.join(model_dir, 'movie_model.pkl')
    
    # Create models directory if it doesn't exist
    os.makedirs(model_dir, exist_ok=True)
    
    print("="*60)
    print("MOVIE GENRE CLASSIFIER - MODEL TRAINING")
    print("="*60)
    
    # Load data
    print("\n[1/4] Loading training data...")
    try:
        df = pd.read_csv(
            data_path,
            sep=' ::: ',
            engine='python',
            names=['ID', 'Title', 'Genre', 'Description'],
            encoding='utf-8'
        )
        print(f"Loaded {len(df)} movie descriptions")
        print(f"Found {df['Genre'].nunique()} unique genres")
        
    except FileNotFoundError:
        print(f"Error: Could not find {data_path}")
        print("Please ensure train_data.txt exists in the data/ directory")
        return False
    except Exception as e:
        print(f"Error loading data: {e}")
        return False
    
    # Build pipeline
    print("\n[2/4] Building model pipeline...")
    model_pipeline = Pipeline([
        ('tfidf', TfidfVectorizer(
            stop_words='english',
            max_features=5000,
            ngram_range=(1, 2),
            min_df=2
        )),
        ('clf', MultinomialNB(alpha=0.1))
    ])
    print("Pipeline created (TF-IDF + Naive Bayes)")
    
    # Train model
    print("\n[3/4] Training model...")
    try:
        model_pipeline.fit(df['Description'], df['Genre'])
        print("Model training complete")
        
        # Cross-validation
        print("\n[4/4] Evaluating model...")
        scores = cross_val_score(model_pipeline, df['Description'], df['Genre'], cv=5)
        print(f"Cross-validation accuracy: {np.mean(scores):.2%} (+/- {np.std(scores):.2%})")
        
    except Exception as e:
        print(f"Error during training: {e}")
        return False
    
    # Save model
    print(f"\n[5/5] Saving model to {model_path}...")
    try:
        with open(model_path, 'wb') as f:
            pickle.dump(model_pipeline, f)
        print("Model saved successfully")
        
    except Exception as e:
        print(f"Error saving model: {e}")
        return False
    
    print("\n" + "="*60)
    print("TRAINING COMPLETE!")
    print("You can now run the application with: python run.py")
    print("="*60 + "\n")
    
    return True

if __name__ == '__main__':
    train_model()