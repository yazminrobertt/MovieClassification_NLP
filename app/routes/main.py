from flask import Blueprint, render_template, request, redirect, url_for, session
from app.models import MovieGenreModel

main_bp = Blueprint('main', __name__)
model_instance = MovieGenreModel()

@main_bp.route('/')
def index():
    """Landing page"""
    return render_template('index.html')

@main_bp.route('/about')
def about():
    """About page explaining the project"""
    return render_template('about.html')

@main_bp.route('/model', methods=['GET', 'POST'])
def model():
    """Model page for predictions"""
    if request.method == 'POST':
        description = request.form.get('description', '').strip()
        if description:
            prediction = model_instance.predict(description)
            if prediction:
                # Store in session for result page
                session['last_prediction'] = {
                    'text': description,
                    'genre': prediction
                }
                return redirect(url_for('main.result'))
        return render_template('model.html', error="Please enter a movie description")
    
    return render_template('model.html')

@main_bp.route('/result')
def result():
    """Result page showing prediction"""
    prediction_data = session.get('last_prediction')
    if not prediction_data:
        return redirect(url_for('main.model'))
    return render_template('result.html', prediction=prediction_data)
