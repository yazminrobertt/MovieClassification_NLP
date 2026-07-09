from flask import Blueprint, jsonify, request

chatbot_bp = Blueprint('chatbot', __name__)

KNOWLEDGE_BASE = {
    "what is this": {
        "response": "This is a Movie Genre Classification system that uses Natural Language Processing to predict movie genres based on plot descriptions. It analyzes the text and classifies it into genres like Action, Comedy, Drama, Horror, and more!",
        "redirect": None
    },
    "how does it work": {
        "response": "The system uses a Machine Learning pipeline with TF-IDF vectorization and a Naive Bayes classifier. It analyzes the words and patterns in movie descriptions to predict the most likely genre. The model was trained on thousands of movie plots!",
        "redirect": "/about"
    },
    "what is nlp": {
        "response": "NLP stands for Natural Language Processing. It's a branch of AI that helps computers understand, interpret, and generate human language. Our project uses NLP to analyze movie plots and extract meaningful patterns for genre classification.",
        "redirect": "/about"
    },
    "how accurate": {
        "response": "The model achieves good accuracy by using TF-IDF features and Naive Bayes classification. The actual accuracy depends on the training data quality and the distinctiveness of genre-specific vocabulary in the descriptions.",
        "redirect": None
    },
    "try model": {
        "response": "You can try the model yourself! Just go to the Model page and paste any movie plot description. The AI will analyze it and predict the genre for you.",
        "redirect": "/model"
    },
    "what genres": {
        "response": "The system can classify movies into various genres including Action, Comedy, Drama, Horror, Romance, Thriller, Science Fiction, Fantasy, Documentary, and more, depending on the training data.",
        "redirect": None
    },
    "about project": {
        "response": "This is an NLP-based movie genre classification project built with Flask, scikit-learn, and machine learning. It demonstrates practical applications of text classification and natural language processing.",
        "redirect": "/about"
    },
    "how to use": {
        "response": "It's simple! Go to the Model page, paste or type a movie plot description, click 'Predict Genre', and the AI will tell you what genre it thinks the movie belongs to. You'll see detailed results on the Result page.",
        "redirect": "/model"
    },
    "what is tfidf": {
        "response": "TF-IDF (Term Frequency-Inverse Document Frequency) is a technique that converts text into numerical features. It identifies important words by considering how frequently they appear in a document versus across all documents.",
        "redirect": "/about"
    },
    "view results": {
        "response": "After you submit a movie description on the Model page, you'll be redirected to the Results page where you can see the predicted genre and detailed analysis of how the model made its decision.",
        "redirect": "/result"
    }
}

def find_best_match(user_query):
    """Find the best matching response from knowledge base"""
    user_query = user_query.lower().strip()

    #exact match
    for key, value in KNOWLEDGE_BASE.items():
        if key in user_query:
            return value
    
    #partial match 
    if "work" in user_query or "function" in user_query:
        return KNOWLEDGE_BASE["how does it work"]
    if "accurate" in user_query or "performance" in user_query:
        return KNOWLEDGE_BASE["how accurate"]
    if "try" in user_query or "test" in user_query or "use" in user_query:
        return KNOWLEDGE_BASE["try model"]
    if "genre" in user_query:
        return KNOWLEDGE_BASE["what genres"]
    if "about" in user_query or "info" in user_query:
        return KNOWLEDGE_BASE["about project"]
    
    return {
        "response": "I'm here to help you understand our Movie Genre Classification project! You can ask me about how it works, what NLP is, how to use the model, what genres we support, or anything else about this project.",
        "redirect": None
    }

@chatbot_bp.route('/chat', methods=['POST'])
def chat():
    """Handle chatbot queries"""
    data = request.get_json()
    user_message = data.get('message', '')
    
    if not user_message:
        return jsonify({
            'response': 'Please ask me a question!',
            'redirect': None
        })
    
    answer = find_best_match(user_message)
    return jsonify(answer)
