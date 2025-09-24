# SMS Spam Detection App

A complete web application for detecting spam SMS messages using machine learning. Built with React frontend and Flask backend.

## Features

- **Real-time Spam Detection**: Analyze SMS messages instantly
- **Machine Learning Powered**: Uses SVM with TF-IDF vectorization
- **Responsive Design**: Works on desktop and mobile devices
- **Confidence Scoring**: Shows prediction confidence levels
- **Local Fallback**: Works offline with keyword-based detection
- **Clean UI**: Modern, intuitive user interface

## Project Structure

```
spam-detection/
├── public/
│   └── index.html
├── src/
│   ├── components/
│   │   ├── SpamDetector.js
│   │   └── SpamDetector.css
│   ├── App.js
│   ├── App.css
│   ├── index.js
│   └── index.css
├── server.py              # Flask backend API
├── requirements.txt       # Python dependencies
├── package.json          # Node.js dependencies
├── finalized_model.sav   # Trained ML model
├── spam.csv             # Training dataset
└── sms_detector.ipynb   # Model training notebook
```

## Setup Instructions

### Backend Setup (Python/Flask)

1. Install Python dependencies:
```bash
pip install -r requirements.txt
```

2. Start the Flask server:
```bash
python server.py
```

The backend API will be available at `http://localhost:5000`

### Frontend Setup (React)

1. Install Node.js dependencies:
```bash
npm install
```

2. Start the React development server:
```bash
npm start
```

The frontend will be available at `http://localhost:3000`

## API Endpoints

### POST /api/predict
Analyze text for spam detection.

**Request:**
```json
{
  "text": "Congratulations! You've won $1000. Click here to claim now!"
}
```

**Response:**
```json
{
  "prediction": "spam",
  "confidence": 0.95,
  "processed_text": "congratul won click claim"
}
```

### GET /api/health
Check API health status.

**Response:**
```json
{
  "status": "healthy",
  "model_loaded": true,
  "vectorizer_loaded": true
}
```

## How It Works

1. **Text Preprocessing**: Messages are tokenized, cleaned, and stemmed
2. **Feature Extraction**: TF-IDF vectorization converts text to numerical features
3. **Classification**: Support Vector Machine (SVM) classifies as spam or ham
4. **Confidence Scoring**: Probability estimates provide confidence levels

## Model Details

- **Algorithm**: Support Vector Machine (SVM) with GridSearchCV
- **Features**: TF-IDF vectorized text features
- **Preprocessing**: Tokenization, stopword removal, Porter stemming
- **Performance**: ~98% accuracy on test dataset
- **Training Data**: 5,572 SMS messages from spam.csv

## Usage Examples

### Spam Messages:
- "FREE entry in 2 a wkly comp to win FA Cup final tkt 21st May 2005"
- "Congratulations ur awarded 500 of CD vouchers or 125gift guaranteed"
- "URGENT! Your mobile No. was awarded £2000 Bonus Caller"

### Ham Messages:  
- "Hey, are we still meeting for lunch today?"
- "Can you pick up milk on your way home?"
- "Thanks for the birthday wishes!"

## Development

To modify the model or add new features:

1. Update the training pipeline in `sms_detector.ipynb`
2. Retrain and save the model as `finalized_model.sav`  
3. Update the preprocessing functions in `server.py` if needed
4. Test the API endpoints with new model

## Technologies Used

**Frontend:**
- React 18
- Axios for API calls
- CSS3 with responsive design
- Modern ES6+ JavaScript

**Backend:**
- Flask web framework
- scikit-learn for ML
- NLTK for text processing
- Pandas for data handling
- CORS for cross-origin requests

**Machine Learning:**
- Support Vector Machine (SVM)
- TF-IDF Vectorization
- GridSearchCV for hyperparameter tuning
- Porter Stemming for text normalization