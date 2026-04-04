Intelligent Phone Recommendation Chatbot

A professional AI-powered assistant designed to help users choose phones efficiently through real-time, context-aware conversations. This chatbot is built as a production-ready backend system with frontend integration capabilities for web or mobile platforms.

Overview

The Intelligent Phone Recommendation Chatbot provides personalized phone suggestions and real-time guidance for customers. It is designed to enhance user engagement and support digital sales, making it suitable for integration into e-commerce platforms or sales support systems.

This project uses:

FastAPI – High-performance backend API for chat handling and multi-turn conversations.
Groq AI API – AI-generated responses using OpenAI-compatible models for context-aware and intelligent answers.
HTML/CSS / Frontend-ready – Clean, responsive interface design ready for integration with web or mobile apps.
Features
Multi-turn, context-aware conversations: Maintains conversation history for smarter interactions.
Personalized phone recommendations: Suggests products based on user preferences and needs.
Integration-ready API: REST/JSON endpoints for frontend or mobile app connections.
Secure and scalable backend: Environment-based API key management, robust error handling.
Analytics-ready: Responses structured for easy logging, insights, and integration with CRM or sales analytics.
Market-relevant chatbot capabilities: Context retention, personalization, conversational flow management, and recommendation generation.
Setup & Installation
Clone the repository (or download the project files).
Install dependencies:
pip install -r requirements.txt
Set your Groq API key:
export GROQ_API_KEY="your_api_key_here"   # Linux / Mac
setx GROQ_API_KEY "your_api_key_here"     # Windows PowerShell
Run the backend server:
uvicorn backend.main:app --reload
Open your frontend interface (HTML/React/Flutter) to interact with the chatbot.
Usage
Type your questions or preferences into the chat interface.
The chatbot responds in real-time with personalized phone recommendations and helpful guidance.
Designed for smooth user experience with multi-turn conversations and contextual awareness.
Notes
Make sure your Groq API key is valid and has access to a supported model (llama-3.1-8b-instant or other available models).
The frontend is responsive and can be customized to match your brand or platform design.
Structured JSON responses make it easy to integrate with analytics or CRM systems.
License

This project is open-source and free to use for personal, educational, or commercial purposes.
