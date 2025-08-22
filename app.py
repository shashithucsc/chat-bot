from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import google.generativeai as genai
import os
import json

# Initialize Flask app
app = Flask(__name__)

# Enable CORS for cross-origin requests (important for API calls from other domains)
CORS(app)

# Configure Google Generative AI
# IMPORTANT: Replace this with your actual Gemini API key
# For production, use environment variables: os.getenv('GEMINI_API_KEY')
# For this demo, you can set it directly or use environment variable
GEMINI_API_KEY = "AIzaSyBIUpOqpRrXBfDKYqIRY4foKylaRKG4YHU"  # Replace with your actual API key

# Configure the Gemini API
genai.configure(api_key=GEMINI_API_KEY)

# Initialize the Gemini model
# Using gemini-2.5-flash-preview-05-20 as requested
model = genai.GenerativeModel('gemini-2.5-flash-preview-05-20')

@app.route('/chat', methods=['POST'])
def chat():
    """
    Main chat endpoint that receives user messages and returns Gemini API responses
    """
    try:
        # Get the JSON data from the request
        data = request.get_json()
        
        # Extract the user message from the request
        user_message = data.get('message', '')
        
        # Validate that a message was provided
        if not user_message:
            return jsonify({'error': 'No message provided'}), 400
        
        # Send the message to Gemini API
        response = model.generate_content(user_message)
        
        # Extract the response text
        bot_response = response.text
        
        # Return the response as JSON
        return jsonify({
            'message': user_message,
            'response': bot_response,
            'status': 'success'
        })
        
    except Exception as e:
        # Handle any errors that occur during processing
        return jsonify({
            'error': f'An error occurred: {str(e)}',
            'status': 'error'
        }), 500

@app.route('/health', methods=['GET'])
def health_check():
    """
    Health check endpoint for monitoring the service
    """
    return jsonify({'status': 'healthy', 'service': 'Gemini Chatbot API'})

@app.route('/', methods=['GET'])
def home():
    """
    Home endpoint that serves the chat interface
    """
    return render_template('index.html')

@app.route('/api', methods=['GET'])
def api_info():
    """
    API information endpoint
    """
    return jsonify({
        'service': 'Gemini Chatbot API',
        'endpoints': {
            'chat': '/chat (POST) - Send a message and get response',
            'health': '/health (GET) - Health check',
            'home': '/ (GET) - Chat interface',
            'api': '/api (GET) - This information'
        },
        'usage': 'Send POST request to /chat with {"message": "your message"}'
    })

if __name__ == '__main__':
    # Run the Flask app
    # In production, use a proper WSGI server like Gunicorn
    app.run(debug=True, host='0.0.0.0', port=5000)
