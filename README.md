# Movie Genre Classification Chatbot

An NLP mini-project that classifies movie genres from text descriptions and provides a chatbot-style interface to interact with the model, built with Flask.

Developed as a mini project for an NLP course.

---

## Features

- Movie genre classification from text descriptions using a trained ML model
- Knowledge-base (KB) driven chatbot that answers questions about the project itself — what it is, how it works, and how to use it
- Falls back to a default response for questions outside the chatbot's knowledge base
- Flask-based backend with a simple REST API

## Tech Stack

| Component | Technology |
|---|---|
| Backend | Flask (Python) |
| Model | Trained classification model (pickled with `pickle`) |
| Chatbot | Knowledge-base (KB) lookup with default fallback response |
| Frontend | HTML/CSS/JS (served via Flask) |

## Project Structure

```
NLP-PROJECT/
├── app/
│   └── routes/
│       ├── main.py       # Main web routes
│       └── chatbot.py    # Chatbot API routes
├── data/                 # Dataset (not included, see below)
├── models/                # Trained model (not included, see below)
├── train.py               # Script to train the classification model
├── run.py                 # App entry point
└── requirements.txt
```

## Data & Model

This repo does not include the dataset or trained model files (excluded due to size).

To run this project locally, you'll need to:
1. Add the following files to the `data/` folder:
   - `train_data.txt`
   - `test_data.txt`
   - `test_data_solution.txt`
2. Run `train.py` to generate the trained model at `models/movie_model.pkl`

## Getting Started

### Prerequisites
- Python 3.x

### Setup

```bash
git clone https://github.com/yazminrobertt/MovieClassification_NLP.git
cd MovieClassification_NLP
pip install -r requirements.txt
```

Add your dataset files to `data/` (see [Data & Model](#data--model) above), then train the model:

```bash
python train.py
```

Run the app:

```bash
python run.py
```

The app will be available locally, with the chatbot API available under `/api`.

## Acknowledgments

Developed for an NLP mini-project by:
1. Nurul Yazmin Binti Ridzwan Robert 
2. 
3.
4.
