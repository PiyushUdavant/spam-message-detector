# Quick Start Guide

## 🚀 Getting Started (2 minutes)

### Option 1: Automatic Setup (Windows)
```bash
# Double-click or run in terminal:
start.bat
```

### Option 2: Manual Setup

1. **Start Backend Server:**
```bash
python server.py
```

2. **Start Frontend (new terminal):**
```bash
npm start
```

3. **Open App:**
- Frontend: http://localhost:3000
- API: http://localhost:5000

## ✅ Verification

Run these tests to verify everything works:

```bash
# Test backend components
python test_backend.py

# Test API endpoints (server must be running)
python test_api.py
```

## 📱 Using the App

1. Open http://localhost:3000
2. Enter an SMS message in the text area
3. Click "Check Message"
4. View the spam/ham prediction with confidence score

### Example Messages to Try:

**Spam Examples:**
- "Congratulations! You've won $1000. Click here to claim now!"
- "FREE entry in 2 a wkly comp to win FA Cup final tkt"
- "URGENT! Your mobile No. was awarded £2000 Bonus Caller"

**Ham Examples:**
- "Hey, are we still meeting for lunch today?"
- "Can you pick up milk on your way home?"
- "Thanks for the birthday wishes!"

## 🔧 Troubleshooting

### Dependencies Issues:
```bash
# Install Python packages individually:
python -m pip install flask flask-cors pandas numpy scikit-learn nltk

# Install Node packages:
npm install
```

### Model Issues:
```bash
# Retrain model with current scikit-learn version:
python retrain_model.py
```

### Port Issues:
- Backend runs on port 5000
- Frontend runs on port 3000
- Make sure these ports are not in use

## 🏗️ Architecture

- **Frontend**: React app with spam detection form
- **Backend**: Flask API with trained ML model
- **Model**: SVM classifier with TF-IDF features
- **Data**: 5,572 SMS messages (spam.csv)

The app works offline with local simulation if the backend is unavailable!