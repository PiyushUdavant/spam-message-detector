from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle
import numpy as np
import pandas as pd
import nltk
import string
from nltk.stem.porter import PorterStemmer
from sklearn.feature_extraction.text import TfidfVectorizer
import os

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    print("Downloading NLTK punkt tokenizer...")
    nltk.download('punkt', quiet=True)

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    print("Downloading NLTK stopwords...")
    nltk.download('stopwords', quiet=True)

app = Flask(__name__)
CORS(app)

# Initialize global variables
model = None
tfidf = None
ps = PorterStemmer()

def get_importantFeatures(sent):
    sent = sent.lower()
    returnList = []
    sent = nltk.word_tokenize(sent)
    for i in sent:
        if i.isalnum():
            returnList.append(i)
    return returnList

def removing_stopWords(sent):
    returnList = []
    for i in sent:
        if i not in nltk.corpus.stopwords.words('english') and i not in string.punctuation:
            returnList.append(i)
    return returnList

def potter_stem(sent):
    returnList = []
    for i in sent:
        returnList.append(ps.stem(i))
    return " ".join(returnList)

def preprocess_text(text):
    """Preprocess text using the same pipeline as training"""
    features = get_importantFeatures(text)
    features = removing_stopWords(features)
    processed_text = potter_stem(features)
    return processed_text

def load_model_and_vectorizer():
    """Load the trained model and vectorizer"""
    global model, tfidf
    
    try:
        # Try loading the new model files first
        if os.path.exists('spam_model_new.sav') and os.path.exists('tfidf_vectorizer.sav'):
            model = pickle.load(open('spam_model_new.sav', 'rb'))
            tfidf = pickle.load(open('tfidf_vectorizer.sav', 'rb'))
            print("New model and vectorizer loaded successfully!")
            return True
        
        # Fallback to old model (with version warning)
        elif os.path.exists('finalized_model.sav'):
            print("Warning: Using old model, there may be version compatibility issues")
            model = pickle.load(open('finalized_model.sav', 'rb'))
            
            # Recreate the TfidfVectorizer
            df = pd.read_csv('spam.csv')
            df = df.drop_duplicates(keep='first')
            
            # Preprocess the training data
            df['imp_feature'] = df['EmailText'].apply(get_importantFeatures)
            df['imp_feature'] = df['imp_feature'].apply(removing_stopWords)
            df['imp_feature'] = df['imp_feature'].apply(potter_stem)
            
            # Create and fit the TfidfVectorizer
            tfidf = TfidfVectorizer(max_features=5000)
            tfidf.fit(df['imp_feature'])
            
            print("Old model loaded with new vectorizer!")
            return True
        
        else:
            print("No model files found!")
            return False
        
    except Exception as e:
        print(f"Error loading model: {str(e)}")
        return False

@app.route('/api/predict', methods=['POST'])
def predict_spam():
    try:
        data = request.get_json()
        
        if not data or 'text' not in data:
            return jsonify({'error': 'No text provided'}), 400
        
        text = data['text'].strip()
        
        if not text:
            return jsonify({'error': 'Empty text provided'}), 400
        
        # Preprocess the text
        processed_text = preprocess_text(text)
        
        # Transform text using TfidfVectorizer
        text_vector = tfidf.transform([processed_text])
        
        # Make prediction
        prediction = model.predict(text_vector)[0]
        
        # Get prediction probabilities for confidence
        try:
            probabilities = model.predict_proba(text_vector)[0]
            confidence = max(probabilities)
        except:
            # If predict_proba is not available, use decision function
            try:
                decision_score = abs(model.decision_function(text_vector)[0])
                # Normalize decision score to probability-like value
                confidence = min(0.5 + (decision_score / 10), 0.99)
            except:
                confidence = 0.8  # Default confidence
        
        # Convert prediction to readable format
        result = 'spam' if prediction == 1 else 'ham'
        
        return jsonify({
            'prediction': result,
            'confidence': float(confidence),
            'processed_text': processed_text
        })
        
    except Exception as e:
        return jsonify({'error': f'Prediction failed: {str(e)}'}), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({
        'status': 'healthy',
        'model_loaded': model is not None,
        'vectorizer_loaded': tfidf is not None
    })

@app.route('/', methods=['GET'])
def home():
    return jsonify({
        'message': 'SMS Spam Detection API',
        'endpoints': {
            '/api/predict': 'POST - Predict if text is spam or ham',
            '/api/health': 'GET - Check API health status'
        }
    })

if __name__ == '__main__':
    print("Loading model and vectorizer...")
    if load_model_and_vectorizer():
        print("Starting Flask server...")
        app.run(debug=True, port=5000)
    else:
        print("Failed to load model. Please check if 'finalized_model.sav' and 'spam.csv' exist.")