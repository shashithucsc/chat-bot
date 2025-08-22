// DOM elements - Get references to important HTML elements
const messageInput = document.getElementById('messageInput');
const sendButton = document.getElementById('sendButton');
const chatMessages = document.getElementById('chatMessages');
const loadingIndicator = document.getElementById('loadingIndicator');
const charCount = document.getElementById('charCount');

// Configuration - API endpoint for the Flask backend
const API_ENDPOINT = '/chat'; // This will be your deployed API URL

// Event listeners - Set up event handlers for user interactions
document.addEventListener('DOMContentLoaded', function() {
    // Focus on input field when page loads
    messageInput.focus();
    
    // Add event listener for send button click
    sendButton.addEventListener('click', handleSendMessage);
    
    // Add event listener for Enter key press in input field
    messageInput.addEventListener('keypress', function(e) {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault(); // Prevent default Enter behavior
            handleSendMessage();
        }
    });
    
    // Add event listener for character counting
    messageInput.addEventListener('input', updateCharCount);
    
    // Initialize character count
    updateCharCount();
});

/**
 * Main function to handle sending messages
 * This function is called when the send button is clicked or Enter is pressed
 */
async function handleSendMessage() {
    // Get the message from the input field
    const message = messageInput.value.trim();
    
    // Validate that a message exists
    if (!message) {
        return; // Don't send empty messages
    }
    
    // Disable input and button while processing
    setInputState(false);
    
    // Show loading indicator
    showLoading(true);
    
    // Add user message to chat display
    addMessageToChat(message, 'user');
    
    // Clear the input field
    messageInput.value = '';
    updateCharCount();
    
    try {
        // Make API call to Flask backend
        const response = await sendMessageToAPI(message);
        
        // Add bot response to chat display
        addMessageToChat(response.response, 'bot');
        
    } catch (error) {
        // Handle any errors that occur
        console.error('Error sending message:', error);
        addMessageToChat('Sorry, I encountered an error. Please try again.', 'bot');
    } finally {
        // Re-enable input and button
        setInputState(true);
        
        // Hide loading indicator
        showLoading(false);
        
        // Focus back on input field
        messageInput.focus();
    }
}

/**
 * Send message to the Flask backend API
 * This function makes an asynchronous HTTP request to the /chat endpoint
 * @param {string} message - The user's message to send
 * @returns {Promise<Object>} - The API response containing the bot's reply
 */
async function sendMessageToAPI(message) {
    // Prepare the request payload
    const requestData = {
        message: message
    };
    
    // Make the API call using fetch
    const response = await fetch(API_ENDPOINT, {
        method: 'POST', // Use POST method as specified in Flask backend
        headers: {
            'Content-Type': 'application/json', // Specify JSON content type
        },
        body: JSON.stringify(requestData) // Convert data to JSON string
    });
    
    // Check if the response is successful
    if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
    }
    
    // Parse the JSON response from the server
    const data = await response.json();
    
    // Return the parsed data
    return data;
}

/**
 * Add a message to the chat display
 * This function dynamically creates and adds message elements to the DOM
 * @param {string} messageText - The text content of the message
 * @param {string} sender - Either 'user' or 'bot' to determine message styling
 */
function addMessageToChat(messageText, sender) {
    // Create a new message container element
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${sender}-message`;
    
    // Create the message content container
    const messageContent = document.createElement('div');
    messageContent.className = 'message-content';
    
    // Create paragraph element for the message text
    const messageParagraph = document.createElement('p');
    messageParagraph.textContent = messageText;
    
    // Create timestamp element
    const timestamp = document.createElement('div');
    timestamp.className = 'message-timestamp';
    timestamp.textContent = getCurrentTimestamp();
    
    // Assemble the message structure
    messageContent.appendChild(messageParagraph);
    messageDiv.appendChild(messageContent);
    messageDiv.appendChild(timestamp);
    
    // Add the message to the chat display
    chatMessages.appendChild(messageDiv);
    
    // Scroll to the bottom to show the latest message
    scrollToBottom();
}

/**
 * Get current timestamp in a readable format
 * @returns {string} - Formatted timestamp string
 */
function getCurrentTimestamp() {
    const now = new Date();
    const hours = now.getHours().toString().padStart(2, '0');
    const minutes = now.getMinutes().toString().padStart(2, '0');
    return `${hours}:${minutes}`;
}

/**
 * Scroll chat messages to the bottom
 * This ensures the latest message is always visible
 */
function scrollToBottom() {
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

/**
 * Show or hide the loading indicator
 * @param {boolean} show - Whether to show or hide the loading indicator
 */
function showLoading(show) {
    if (show) {
        loadingIndicator.classList.add('show');
    } else {
        loadingIndicator.classList.remove('show');
    }
}

/**
 * Enable or disable the input field and send button
 * @param {boolean} enabled - Whether to enable or disable the input elements
 */
function setInputState(enabled) {
    messageInput.disabled = !enabled;
    sendButton.disabled = !enabled;
}

/**
 * Update the character counter display
 * This function is called whenever the user types in the input field
 */
function updateCharCount() {
    const currentLength = messageInput.value.length;
    charCount.textContent = currentLength;
    
    // Change color when approaching limit
    if (currentLength > 900) {
        charCount.style.color = '#ff6b6b'; // Red for high count
    } else if (currentLength > 800) {
        charCount.style.color = '#ffd93d'; // Yellow for medium count
    } else {
        charCount.style.color = 'rgba(255, 255, 255, 0.6)'; // Default white with opacity
    }
}

/**
 * Utility function to handle API errors gracefully
 * This can be expanded to show user-friendly error messages
 * @param {Error} error - The error object from the API call
 */
function handleAPIError(error) {
    console.error('API Error:', error);
    
    // You can customize error handling here
    // For example, show different messages for different error types
    if (error.message.includes('Failed to fetch')) {
        return 'Network error. Please check your connection.';
    } else if (error.message.includes('HTTP error')) {
        return 'Server error. Please try again later.';
    } else {
        return 'An unexpected error occurred. Please try again.';
    }
}
