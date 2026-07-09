
document.addEventListener('DOMContentLoaded', function() {
    const chatbotButton = document.getElementById('chatbotButton');
    const chatbotContainer = document.getElementById('chatbotContainer');
    const chatbotClose = document.getElementById('chatbotClose');
    const chatbotInput = document.getElementById('chatbotInput');
    const chatbotSend = document.getElementById('chatbotSend');
    const chatbotMessages = document.getElementById('chatbotMessages');

    // Toggle chatbot visibility
    chatbotButton.addEventListener('click', function() {
        chatbotContainer.classList.toggle('active');
        if (chatbotContainer.classList.contains('active')) {
            chatbotInput.focus();
        }
    });

    chatbotClose.addEventListener('click', function() {
        chatbotContainer.classList.remove('active');
    });

    // Handle quick question buttons
    document.addEventListener('click', function(e) {
        if (e.target.classList.contains('quick-btn')) {
            const question = e.target.getAttribute('data-question');
            sendMessage(question);
        }
    });

    // Send message on button click
    chatbotSend.addEventListener('click', function() {
        const message = chatbotInput.value.trim();
        if (message) {
            sendMessage(message);
        }
    });

    // Send message on Enter key
    chatbotInput.addEventListener('keypress', function(e) {
        if (e.key === 'Enter') {
            const message = chatbotInput.value.trim();
            if (message) {
                sendMessage(message);
            }
        }
    });

    function sendMessage(message) {
        // Display user message
        addMessage(message, 'user');
        chatbotInput.value = '';

        // Show typing indicator
        const typingIndicator = addTypingIndicator();

        // Send to backend
        fetch('/api/chat', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ message: message })
        })
        .then(response => response.json())
        .then(data => {
            // Remove typing indicator
            typingIndicator.remove();

            // Display bot response
            addMessage(data.response, 'bot');

            // Handle redirect if provided
            if (data.redirect) {
                setTimeout(() => {
                    addRedirectButton(data.redirect);
                }, 500);
            }
        })
        .catch(error => {
            console.error('Error:', error);
            typingIndicator.remove();
            addMessage('Sorry, I encountered an error. Please try again.', 'bot');
        });
    }

    function addMessage(text, sender) {
        const messageDiv = document.createElement('div');
        messageDiv.className = sender === 'user' ? 'user-message' : 'bot-message';
        
        const messagePara = document.createElement('p');
        messagePara.textContent = text;
        
        messageDiv.appendChild(messagePara);
        chatbotMessages.appendChild(messageDiv);
        
        // Scroll to bottom
        chatbotMessages.scrollTop = chatbotMessages.scrollHeight;

        return messageDiv;
    }

    function addTypingIndicator() {
        const typingDiv = document.createElement('div');
        typingDiv.className = 'bot-message typing-indicator';
        typingDiv.innerHTML = '<p>Typing<span class="dots">...</span></p>';
        chatbotMessages.appendChild(typingDiv);
        chatbotMessages.scrollTop = chatbotMessages.scrollHeight;
        return typingDiv;
    }

    function addRedirectButton(url) {
        const buttonDiv = document.createElement('div');
        buttonDiv.className = 'bot-message';
        
        const button = document.createElement('button');
        button.className = 'quick-btn';
        button.textContent = 'Go to this page';
        button.style.marginTop = '0.5rem';
        button.onclick = function() {
            window.location.href = url;
        };
        
        buttonDiv.appendChild(button);
        chatbotMessages.appendChild(buttonDiv);
        chatbotMessages.scrollTop = chatbotMessages.scrollHeight;
    }
});