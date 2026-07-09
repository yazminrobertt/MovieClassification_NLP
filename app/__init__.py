from flask import Flask
import os

def create_app():
    app = Flask(__name__)
    
    # Simple configuration
    app.config['SECRET_KEY'] = 'NLP-F4'
    app.config['MODEL_PATH'] = os.path.join('models', 'movie_model.pkl')
    app.config['DATA_PATH'] = os.path.join('data', 'train_data.txt')
    
    # Ensure directories exist
    os.makedirs('models', exist_ok=True)
    os.makedirs('data', exist_ok=True)
    
    # Register blueprints
    from app.routes.main import main_bp
    from app.routes.chatbot import chatbot_bp
    
    app.register_blueprint(main_bp)
    app.register_blueprint(chatbot_bp, url_prefix='/api')
    
    return app
