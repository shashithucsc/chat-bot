#!/usr/bin/env python3
"""
Simple test script to verify the Flask chatbot API functionality
Run this after starting your Flask server to test the API endpoints
"""

import requests
import json

# Base URL for your Flask server (change if running on different port)
BASE_URL = "http://localhost:5000"

def test_home_endpoint():
    """Test the home endpoint that serves the chat interface"""
    print("Testing home endpoint...")
    try:
        response = requests.get(f"{BASE_URL}/")
        if response.status_code == 200:
            print("✅ Home endpoint working! (Serves HTML chat interface)")
            print("   This endpoint now serves the chat interface instead of JSON")
        else:
            print(f"❌ Home endpoint failed with status: {response.status_code}")
    except Exception as e:
        print(f"❌ Error testing home endpoint: {e}")

def test_api_info_endpoint():
    """Test the API info endpoint that provides API information"""
    print("\nTesting API info endpoint...")
    try:
        response = requests.get(f"{BASE_URL}/api")
        if response.status_code == 200:
            data = response.json()
            print("✅ API info endpoint working!")
            print(f"Service: {data.get('service')}")
            print("Available endpoints:")
            for endpoint, description in data.get('endpoints', {}).items():
                print(f"  - {endpoint}: {description}")
        else:
            print(f"❌ API info endpoint failed with status: {response.status_code}")
    except Exception as e:
        print(f"❌ Error testing API info endpoint: {e}")

def test_health_endpoint():
    """Test the health check endpoint"""
    print("\nTesting health endpoint...")
    try:
        response = requests.get(f"{BASE_URL}/health")
        if response.status_code == 200:
            data = response.json()
            print("✅ Health endpoint working!")
            print(f"Status: {data.get('status')}")
        else:
            print(f"❌ Health endpoint failed with status: {response.status_code}")
    except Exception as e:
        print(f"❌ Error testing health endpoint: {e}")

def test_chat_endpoint():
    """Test the main chat endpoint"""
    print("\nTesting chat endpoint...")
    
    # Test data
    test_message = "Hello! This is a test message."
    
    try:
        response = requests.post(
            f"{BASE_URL}/chat",
            json={"message": test_message},
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 200:
            data = response.json()
            print("✅ Chat endpoint working!")
            print(f"User message: {data.get('message')}")
            print(f"AI response: {data.get('response')[:100]}...")  # Show first 100 chars
            print(f"Status: {data.get('status')}")
        else:
            print(f"❌ Chat endpoint failed with status: {response.status_code}")
            try:
                error_data = response.json()
                print(f"Error details: {error_data}")
            except:
                print(f"Response text: {response.text}")
                
    except Exception as e:
        print(f"❌ Error testing chat endpoint: {e}")

def test_error_handling():
    """Test error handling with invalid requests"""
    print("\nTesting error handling...")
    
    # Test with no message
    try:
        response = requests.post(
            f"{BASE_URL}/chat",
            json={},
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 400:
            print("✅ Error handling working (no message)")
        else:
            print(f"❌ Expected 400 error, got: {response.status_code}")
            
    except Exception as e:
        print(f"❌ Error testing error handling: {e}")
    
    # Test with invalid JSON
    try:
        response = requests.post(
            f"{BASE_URL}/chat",
            data="invalid json",
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 400:
            print("✅ Error handling working (invalid JSON)")
        else:
            print(f"❌ Expected 400 error, got: {response.status_code}")
            
    except Exception as e:
        print(f"❌ Error testing error handling: {e}")

def main():
    """Run all tests"""
    print("🚀 Starting API tests...")
    print("=" * 50)
    
    test_home_endpoint()
    test_api_info_endpoint()
    test_health_endpoint()
    test_chat_endpoint()
    test_error_handling()
    
    print("\n" + "=" * 50)
    print("🎯 API testing completed!")
    
    print("\n📝 Next steps:")
    print("1. If all tests passed, your API is ready for deployment!")
    print("2. Deploy to Railway, Render, or Heroku")
    print("3. Update the BASE_URL in your Next.js project to use the deployed URL")
    print("4. Test the deployed API from your Next.js application")

if __name__ == "__main__":
    main()
