#!/usr/bin/env python3
"""
Quick test script for the spam detection backend
"""
import pickle
import pandas as pd
import nltk
from nltk.stem.porter import PorterStemmer
from sklearn.feature_extraction.text import TfidfVectorizer
import os

def test_setup():
    print("Testing spam detection setup...")
    
    # Check if required files exist
    if os.path.exists('spam_model_new.sav') and os.path.exists('tfidf_vectorizer.sav'):
        print("[OK] New model files found")
        model_file = 'spam_model_new.sav'
        use_new_model = True
    elif os.path.exists('finalized_model.sav'):
        print("[OK] Old model file found")
        model_file = 'finalized_model.sav'
        use_new_model = False
    else:
        print("[ERROR] No model files found")
        return False
        
    if not os.path.exists('spam.csv'):
        print("[ERROR] spam.csv missing")
        return False
    else:
        print("[OK] spam.csv found")
    
    # Test NLTK
    try:
        nltk.data.find('tokenizers/punkt')
        print("[OK] NLTK punkt tokenizer available")
    except LookupError:
        print("Downloading NLTK punkt tokenizer...")
        nltk.download('punkt', quiet=True)
        print("[OK] NLTK punkt tokenizer downloaded")
    
    try:
        nltk.data.find('corpora/stopwords')
        print("[OK] NLTK stopwords available")
    except LookupError:
        print("Downloading NLTK stopwords...")
        nltk.download('stopwords', quiet=True)
        print("[OK] NLTK stopwords downloaded")
    
    # Test model loading
    try:
        model = pickle.load(open(model_file, 'rb'))
        print("[OK] Model loaded successfully")
        
        if use_new_model:
            # Load vectorizer for new model
            tfidf = pickle.load(open('tfidf_vectorizer.sav', 'rb'))
            print("[OK] TF-IDF vectorizer loaded")
        
        # Test data loading
        df = pd.read_csv('spam.csv')
        print(f"[OK] Dataset loaded: {len(df)} samples")
        
        # Test preprocessing
        ps = PorterStemmer()
        test_text = "Free entry to win cash prize"
        tokens = nltk.word_tokenize(test_text.lower())
        print(f"[OK] Text preprocessing works: '{test_text}' -> {tokens}")
        
        print("\nAll tests passed! Backend should work correctly.")
        return True
        
    except Exception as e:
        print(f"[ERROR] Error: {str(e)}")
        return False

if __name__ == "__main__":
    test_setup()