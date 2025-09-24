#!/usr/bin/env python3
"""
Retrain the spam detection model with current scikit-learn version
"""
import pandas as pd
import numpy as np
import nltk
import string
from nltk.stem.porter import PorterStemmer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn import svm
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.preprocessing import LabelEncoder
import pickle

# Download NLTK data if needed
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', quiet=True)

try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords', quiet=True)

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
    ps = PorterStemmer()
    returnList = []
    for i in sent:
        returnList.append(ps.stem(i))
    return " ".join(returnList)

def retrain_model():
    print("Loading and preprocessing data...")
    
    # Load data
    df = pd.read_csv('spam.csv')
    df = df.drop_duplicates(keep='first')
    
    # Encode labels
    encoder = LabelEncoder()
    df['Label'] = encoder.fit_transform(df['Label'])
    
    # Preprocess text
    df['imp_feature'] = df['EmailText'].apply(get_importantFeatures)
    df['imp_feature'] = df['imp_feature'].apply(removing_stopWords)
    df['imp_feature'] = df['imp_feature'].apply(potter_stem)
    
    print(f"Dataset shape: {df.shape}")
    
    # Split data
    X = df['imp_feature']
    y = df['Label']
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)
    
    print("Training TF-IDF vectorizer...")
    # Create TF-IDF vectorizer
    tfidf = TfidfVectorizer(max_features=5000)
    X_train_tfidf = tfidf.fit_transform(X_train)
    X_test_tfidf = tfidf.transform(X_test)
    
    print("Training SVM model...")
    # Train SVM (simplified for faster training)
    model = svm.SVC(kernel='linear', C=1.0, probability=True, random_state=42)
    model.fit(X_train_tfidf, y_train)
    
    # Test accuracy
    train_accuracy = model.score(X_train_tfidf, y_train)
    test_accuracy = model.score(X_test_tfidf, y_test)
    
    print(f"Training accuracy: {train_accuracy:.4f}")
    print(f"Test accuracy: {test_accuracy:.4f}")
    
    # Save model and vectorizer
    print("Saving model and vectorizer...")
    pickle.dump(model, open('spam_model_new.sav', 'wb'))
    pickle.dump(tfidf, open('tfidf_vectorizer.sav', 'wb'))
    
    print("Model retrained and saved successfully!")
    print("Files created: spam_model_new.sav, tfidf_vectorizer.sav")
    
    return model, tfidf

if __name__ == "__main__":
    retrain_model()