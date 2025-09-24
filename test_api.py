#!/usr/bin/env python3
"""
Test the Flask API endpoints
"""
import requests
import json
import time
import subprocess
import sys
from threading import Thread

def test_api():
    """Test the API endpoints"""
    base_url = "http://localhost:5000"
    
    print("Testing API endpoints...")
    
    # Test health endpoint
    try:
        response = requests.get(f"{base_url}/api/health", timeout=5)
        if response.status_code == 200:
            print("[OK] Health endpoint working")
            print(f"Response: {response.json()}")
        else:
            print(f"[ERROR] Health endpoint failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"[ERROR] Could not connect to server: {e}")
        return False
    
    # Test prediction endpoint with spam message
    spam_text = "Congratulations! You've won $1000. Click here to claim now!"
    try:
        response = requests.post(
            f"{base_url}/api/predict",
            json={"text": spam_text},
            timeout=10
        )
        if response.status_code == 200:
            result = response.json()
            print(f"[OK] Spam prediction: {result['prediction']} (confidence: {result['confidence']:.3f})")
        else:
            print(f"[ERROR] Spam prediction failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"[ERROR] Spam prediction error: {e}")
        return False
    
    # Test prediction endpoint with ham message
    ham_text = "Hey, are we still meeting for lunch today?"
    try:
        response = requests.post(
            f"{base_url}/api/predict",
            json={"text": ham_text},
            timeout=10
        )
        if response.status_code == 200:
            result = response.json()
            print(f"[OK] Ham prediction: {result['prediction']} (confidence: {result['confidence']:.3f})")
        else:
            print(f"[ERROR] Ham prediction failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"[ERROR] Ham prediction error: {e}")
        return False
    
    print("\nAll API tests passed!")
    return True

if __name__ == "__main__":
    print("Make sure the Flask server is running (python server.py)")
    print("Waiting 3 seconds before testing...")
    time.sleep(3)
    test_api()