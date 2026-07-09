from app import create_app
import os

app = create_app()

if __name__ == '__main__':
    # Check if model exists
    if not os.path.exists('models/movie_model.pkl'):
        print("\n" + "="*60)
        print("WARNING: Model file not found!")
        print("Please run 'python train.py' first to train the model.")
        print("="*60 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
