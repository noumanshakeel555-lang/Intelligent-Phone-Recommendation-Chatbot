# Intelligent Phone Recommendation Chatbot

A professional AI-powered assistant designed to help users choose phones efficiently through real-time, context-aware conversations. This chatbot is built as a production-ready backend system with modern web technologies.

## Overview

The Intelligent Phone Recommendation Chatbot provides personalized phone suggestions and real-time guidance for customers. It is designed to enhance user engagement and support digital sales, making the shopping experience seamless and intelligent.

**Tech Stack:**
- **FastAPI** – High-performance backend API for chat handling and multi-turn conversations
- **Groq AI API** – AI-generated responses using OpenAI-compatible models for context-aware and intelligent answers
- **HTML/CSS / Frontend-ready** – Clean, responsive interface design ready for integration with web or mobile apps

## Features

- ✨ **Multi-turn, context-aware conversations** – Maintains conversation history for smarter interactions
- 🎯 **Personalized phone recommendations** – Suggests products based on user preferences and needs
- 🔌 **Integration-ready API** – REST/JSON endpoints for frontend or mobile app connections
- 🔒 **Secure and scalable backend** – Environment-based API key management, robust error handling
- 📊 **Analytics-ready** – Responses structured for easy logging, insights, and integration with CRM or sales analytics
- 💬 **Market-relevant chatbot capabilities** – Context retention, personalization, conversational flow management, and recommendation generation

## Setup & Installation

1. **Clone the repository** (or download the project files)

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set your Groq API key:**
   ```bash
   export GROQ_API_KEY="your_api_key_here"   # Linux / Mac
   setx GROQ_API_KEY "your_api_key_here"     # Windows PowerShell
   ```

4. **Run the backend server:**
   ```bash
   uvicorn backend.main:app --reload
   ```

5. **Open your frontend interface** (HTML/React/Flutter) to interact with the chatbot

## Usage

1. Type your questions or preferences into the chat interface
2. The chatbot responds in real-time with personalized phone recommendations and helpful guidance
3. Designed for smooth user experience with multi-turn conversations and contextual awareness

## Notes

- ⚠️ Make sure your Groq API key is valid and has access to a supported model (llama-3.1-8b-instant or other available models)
- 🎨 The frontend is responsive and can be customized to match your brand or platform design
- 📈 Structured JSON responses make it easy to integrate with analytics or CRM systems

## License

This project is open-source and free to use for personal, educational, or commercial purposes.
