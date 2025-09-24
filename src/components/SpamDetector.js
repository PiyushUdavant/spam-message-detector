import React, { useState } from 'react';
import axios from 'axios';
import './SpamDetector.css';

const SpamDetector = () => {
  const [text, setText] = useState('');
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleSubmit = async (e) => {
    e.preventDefault();
    
    if (!text.trim()) {
      setError('Please enter some text to analyze');
      return;
    }

    setLoading(true);
    setError('');
    setResult(null);

    try {
      const response = await axios.post('/api/predict', {
        text: text.trim()
      });
      
      setResult(response.data);
    } catch (err) {
      if (err.response) {
        setError(err.response.data.error || 'Server error occurred');
      } else if (err.request) {
        setError('Unable to connect to server. Using local simulation...');
        simulateLocalPrediction();
      } else {
        setError('An unexpected error occurred');
      }
    } finally {
      setLoading(false);
    }
  };

  const simulateLocalPrediction = () => {
    const spamKeywords = [
      'free', 'winner', 'congratulations', 'claim', 'prize', '$', 'urgent',
      'limited time', 'click now', 'call now', 'txt', 'stop', '150p',
      'guaranteed', 'cash', 'money', 'offer', 'deal', 'save', 'discount'
    ];
    
    const textLower = text.toLowerCase();
    const spamScore = spamKeywords.filter(keyword => 
      textLower.includes(keyword)
    ).length;
    
    const isSpam = spamScore >= 2;
    const confidence = Math.min(0.5 + (spamScore * 0.15), 0.95);
    
    setResult({
      prediction: isSpam ? 'spam' : 'ham',
      confidence: confidence,
      isSimulated: true
    });
  };

  const handleClear = () => {
    setText('');
    setResult(null);
    setError('');
  };

  const getResultColor = () => {
    if (!result) return '';
    return result.prediction === 'spam' ? 'spam' : 'ham';
  };

  return (
    <div className="spam-detector">
      <div className="container">
        <h1 className="title">SMS Spam Detector</h1>
        <p className="subtitle">Enter your message below to check if it's spam or ham</p>
        
        <form onSubmit={handleSubmit} className="form">
          <div className="input-group">
            <label htmlFor="messageText" className="label">
              Enter your message:
            </label>
            <textarea
              id="messageText"
              value={text}
              onChange={(e) => setText(e.target.value)}
              placeholder="Type your SMS message here..."
              className="textarea"
              rows="4"
              maxLength="500"
            />
            <div className="char-count">
              {text.length}/500 characters
            </div>
          </div>

          {error && (
            <div className="error-message">
              {error}
            </div>
          )}

          <div className="button-group">
            <button 
              type="submit" 
              disabled={loading || !text.trim()}
              className="submit-button"
            >
              {loading ? 'Analyzing...' : 'Check Message'}
            </button>
            
            <button 
              type="button" 
              onClick={handleClear}
              className="clear-button"
              disabled={loading}
            >
              Clear
            </button>
          </div>
        </form>

        {result && (
          <div className={`result-container ${getResultColor()}`}>
            <div className="result-header">
              <h2>Analysis Result</h2>
              {result.isSimulated && (
                <span className="simulation-badge">Local Simulation</span>
              )}
            </div>
            
            <div className="result-content">
              <div className="prediction">
                <span className="label">Prediction:</span>
                <span className={`value ${result.prediction}`}>
                  {result.prediction === 'spam' ? '🚨 SPAM' : '✅ NOT SPAM (HAM)'}
                </span>
              </div>
              
              <div className="confidence">
                <span className="label">Confidence:</span>
                <span className="value">
                  {(result.confidence * 100).toFixed(1)}%
                </span>
              </div>
              
              <div className="confidence-bar">
                <div 
                  className="confidence-fill"
                  style={{ width: `${result.confidence * 100}%` }}
                />
              </div>
            </div>
            
            <div className="result-explanation">
              {result.prediction === 'spam' ? (
                <p>⚠️ This message appears to be spam. Be cautious about clicking links or providing personal information.</p>
              ) : (
                <p>✅ This message appears to be legitimate (ham). It's likely safe to read and respond to.</p>
              )}
            </div>
          </div>
        )}

        <div className="info-section">
          <h3>How it works</h3>
          <p>
            This spam detector uses machine learning to analyze text messages and determine 
            whether they are spam or legitimate messages (ham). The model was trained on 
            thousands of SMS messages using features like word frequency, text preprocessing, 
            and Support Vector Machine (SVM) classification.
          </p>
        </div>
      </div>
    </div>
  );
};

export default SpamDetector;