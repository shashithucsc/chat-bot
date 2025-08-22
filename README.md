# 🤖 Gemini Chatbot API

A complete chatbot application built with Flask backend and HTML frontend, powered by Google's Gemini AI. This application can be deployed on free hosting platforms and called via API from your Next.js project.

## 🚀 Features

- **Flask Backend**: RESTful API with `/chat` endpoint
- **Gemini AI Integration**: Uses Google's latest Gemini 2.5 Flash model
- **Modern Frontend**: Clean, responsive chat interface
- **CORS Enabled**: Ready for cross-origin API calls
- **Error Handling**: Comprehensive error handling and user feedback
- **Responsive Design**: Works on desktop and mobile devices

## 📁 Project Structure

```
chat-bot/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── Procfile              # Deployment configuration
├── runtime.txt           # Python version specification
├── templates/
│   └── index.html        # Main chat interface
├── static/
│   ├── style.css         # CSS styling
│   └── script.js         # Frontend JavaScript logic
└── README.md             # This file
```

## 🛠️ Setup Instructions

### Prerequisites

- Python 3.8 or higher
- Google Gemini API key ([Get it here](https://makersuite.google.com/app/apikey))

### Local Development

1. **Clone or download the project files**

2. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure your Gemini API key**
   
   Open `app.py` and replace the placeholder:
   ```python
   GEMINI_API_KEY = "YOUR_ACTUAL_API_KEY_HERE"
   ```
   
   **⚠️ Security Note**: For production, use environment variables:
   ```python
   GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
   ```

4. **Run the Flask application**
   ```bash
   python app.py
   ```

5. **Open your browser**
   
   Navigate to `http://localhost:5000` to see the chat interface.

## 🌐 Deployment to Free Hosting

### Option 1: Railway (Recommended)

1. **Create a Railway account** at [railway.app](https://railway.app)
2. **Connect your GitHub repository** or upload the files
3. **Set environment variables**:
   - `GEMINI_API_KEY`: Your actual Gemini API key
4. **Deploy** - Railway will automatically detect the Flask app

### Option 2: Render

1. **Create a Render account** at [render.com](https://render.com)
2. **Create a new Web Service**
3. **Upload your code** or connect GitHub
4. **Set environment variables**:
   - `GEMINI_API_KEY`: Your actual Gemini API key
5. **Deploy** with the command: `gunicorn app:app`

### Option 3: Heroku

1. **Create a Heroku account** at [heroku.com](https://heroku.com)
2. **Install Heroku CLI** and login
3. **Create a new app**:
   ```bash
   heroku create your-app-name
   ```
4. **Set environment variable**:
   ```bash
   heroku config:set GEMINI_API_KEY=your_actual_key
   ```
5. **Deploy**:
   ```bash
   git add .
   git commit -m "Initial deployment"
   git push heroku main
   ```

## 🔌 API Integration with Next.js

Once deployed, you can call the chatbot API from your Next.js project:

### Basic Usage

```javascript
// Example API call from Next.js
const sendMessage = async (message) => {
  try {
    const response = await fetch('https://your-deployed-app.railway.app/chat', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ message: message })
    });
    
    const data = await response.json();
    return data.response; // The AI's reply
  } catch (error) {
    console.error('Error:', error);
    return 'Sorry, I encountered an error.';
  }
};
```

### Next.js API Route Example

```javascript
// pages/api/chat.js
export default async function handler(req, res) {
  if (req.method !== 'POST') {
    return res.status(405).json({ message: 'Method not allowed' });
  }

  try {
    const { message } = req.body;
    
    // Forward the message to your deployed chatbot
    const chatbotResponse = await fetch('https://your-deployed-app.railway.app/chat', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ message })
    });
    
    const data = await chatbotResponse.json();
    res.status(200).json(data);
  } catch (error) {
    res.status(500).json({ error: 'Failed to get response from chatbot' });
  }
}
```

### React Component Example

```jsx
// components/ChatBot.jsx
import { useState } from 'react';

export default function ChatBot() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState('');
  const [isLoading, setIsLoading] = useState(false);

  const sendMessage = async () => {
    if (!input.trim()) return;
    
    const userMessage = { text: input, sender: 'user' };
    setMessages(prev => [...prev, userMessage]);
    setInput('');
    setIsLoading(true);
    
    try {
      const response = await fetch('/api/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message: input })
      });
      
      const data = await response.json();
      const botMessage = { text: data.response, sender: 'bot' };
      setMessages(prev => [...prev, botMessage]);
    } catch (error) {
      console.error('Error:', error);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="chat-container">
      <div className="messages">
        {messages.map((msg, i) => (
          <div key={i} className={`message ${msg.sender}`}>
            {msg.text}
          </div>
        ))}
        {isLoading && <div className="loading">AI is thinking...</div>}
      </div>
      
      <div className="input-area">
        <input
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyPress={(e) => e.key === 'Enter' && sendMessage()}
          placeholder="Type your message..."
        />
        <button onClick={sendMessage}>Send</button>
      </div>
    </div>
  );
}
```

## 📡 API Endpoints

### POST `/chat`
Main endpoint for sending messages to the AI.

**Request Body:**
```json
{
  "message": "Your message here"
}
```

**Response:**
```json
{
  "message": "Your message here",
  "response": "AI's reply here",
  "status": "success"
}
```

### GET `/health`
Health check endpoint for monitoring.

**Response:**
```json
{
  "status": "healthy",
  "service": "Gemini Chatbot API"
}
```

### GET `/`
API information and usage instructions.

## 🔧 Configuration

### Environment Variables

- `GEMINI_API_KEY`: Your Google Gemini API key (required)
- `PORT`: Port number (optional, defaults to 5000)

### Customization

- **Model**: Change the Gemini model in `app.py`:
  ```python
  model = genai.GenerativeModel('gemini-2.5-flash-preview-05-20')
  ```
- **Styling**: Modify `static/style.css` for custom appearance
- **Behavior**: Adjust chat logic in `static/script.js`

## 🚨 Security Considerations

1. **Never commit API keys** to version control
2. **Use environment variables** in production
3. **Enable HTTPS** on your deployment platform
4. **Consider rate limiting** for production use
5. **Validate input** on both frontend and backend

## 🐛 Troubleshooting

### Common Issues

1. **API Key Error**: Ensure your Gemini API key is correct and has sufficient quota
2. **CORS Issues**: The app includes CORS headers, but check your deployment platform settings
3. **Port Issues**: Some platforms require specific port configurations
4. **Dependencies**: Ensure all requirements are properly installed

### Debug Mode

For local development, the app runs in debug mode. Check the console for detailed error messages.

## 📚 Learning Resources

- [Flask Documentation](https://flask.palletsprojects.com/)
- [Google Generative AI](https://ai.google.dev/)
- [Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API)
- [Next.js API Routes](https://nextjs.org/docs/api-routes/introduction)

## 🤝 Contributing

This is a university project template. Feel free to:
- Add new features
- Improve error handling
- Enhance the UI/UX
- Add more AI models
- Implement user authentication

## 📄 License

This project is open source and available under the MIT License.

---

**Happy Coding! 🎉**

For questions or issues, check the troubleshooting section or review the code comments for detailed explanations.
