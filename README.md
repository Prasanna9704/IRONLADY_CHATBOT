**Iron Lady Chatbot**

This project is a simple FAQ chatbot built to answer common questions about Iron Lady’s leadership programs. The chatbot provides a clean web interface where users can interact and receive quick answers. It was developed as a lightweight, extensible solution that demonstrates integration of a backend, frontend, and AI-powered responses.

**Tools / Tech Stack Used**

- Backend: Flask (Python) for handling requests and responses
- Frontend: HTML, CSS, and JavaScript for the user interface
- Data Handling: JSON file used to store FAQ knowledge base
- AI Integration: Google Gemini API for natural language responses
- Environment Management: Python-dotenv for managing API keys securely

**How to Run the Code**

1. Clone the repository:
git clone https://github.com/Prasanna9704/IRONLADY_CHATBOT.git
cd IRONLADY_CHATBOT

2. Install dependencies:
pip install -r requirements.txt

3. Add your Gemini API key in a .env file:
GEMINI_API_KEY=your_api_key_here

**Kind Note**: For security reasons, the .env file containing API keys is included in .gitignore and is not shared on GitHub. Therefore, to run the project locally, please add your own Gemini API key in a .env file. This ensures safe handling of credentials while allowing the chatbot to function correctly.

4. Run the Flask server:
python app.py

5. Open the chatbot in your browser:
http://127.0.0.1:5000/

**Features Implemented**

- FAQ Answering: Responds to common questions like program duration, mode of delivery, certifications, and mentors
- AI Support: Uses Google Gemini for flexible responses beyond predefined FAQs
- User-Friendly Interface: Simple chat-like interface to ask questions and view responses
- Extensible Design: FAQs are stored in a JSON file, making it easy to update or add new questions
- Secure Key Handling: Environment variables used for API key management

**Summary**

The Iron Lady Chatbot is a practical demonstration of building an FAQ-based assistant with optional AI capabilities. It highlights how a simple Flask backend, lightweight frontend, and AI API integration can be combined to create an interactive chatbot. The design ensures maintainability, clarity, and easy extensibility, making it suitable for real-world adaptation and further development.