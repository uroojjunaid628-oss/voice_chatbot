
# Voice Chatbot using Groq

## Project Overview

This project is a voice-enabled AI chatbot built with Python. It allows users to interact with an AI model using their voice instead of typing. The application listens to the user's speech, converts it into text, sends the text to a Groq Large Language Model (LLM), receives a response, and converts that response back into speech.

The project was developed to understand how modern AI chatbots combine Speech-to-Text (STT), Large Language Models (LLMs), and Text-to-Speech (TTS) into one complete application.

---

# Features

- Voice-based conversation
- Speech-to-Text input
- AI responses using Groq
- Text-to-Speech output
- Simple modular code structure
- Environment variable support
- Easy to extend and customize

---

# Technologies Used

- Python
- Groq API
- LangChain
- SpeechRecognition
- Edge-TTS (or configured TTS library)
- pygame
- python-dotenv

---

# Libraries Used

## 1. langchain-groq

This library connects Python applications with Groq's LLMs through LangChain. It simplifies sending prompts and receiving AI-generated responses.

Why it is used:
- Easy integration with Groq
- Clean API
- Supports different Groq models
- Makes chatbot code simpler

---

## 2. python-dotenv

Loads environment variables from a `.env` file.

Why it is used:
- Keeps API keys secure
- Avoids hardcoding credentials
- Makes the project easier to share

Example:

```python
from dotenv import load_dotenv
load_dotenv()
```

---

## 3. SpeechRecognition

Used for converting spoken audio into text.

Responsibilities:
- Accesses the microphone
- Records audio
- Sends audio to the speech recognition engine
- Returns recognized text

---

## 4. Edge-TTS / Text-to-Speech

Converts chatbot responses into spoken audio.

Benefits:
- Natural voice quality
- Multiple languages
- Suitable for AI assistants

---

## 5. pygame

Used for playing generated audio files.

Responsibilities:
- Loads audio
- Plays speech
- Stops playback when complete

---

# Project Structure

```
VOICE_CHATBOT/
│
├── .env
├── requirements.txt
├── speech_to_text.py
├── text_to_speech.py
├── voice_chatbot.py
├── __pycache__/
└── venv/
```

# File Description

## voice_chatbot.py

Main entry point of the application.

Responsibilities:
- Initializes chatbot
- Takes voice input
- Sends prompt to Groq
- Receives response
- Calls Text-to-Speech
- Controls conversation flow

## speech_to_text.py

Responsible for:
- Recording microphone input
- Converting speech into text
- Returning text to the chatbot

## text_to_speech.py

Responsible for:
- Receiving chatbot response
- Generating speech
- Playing audio

## requirements.txt

Contains all project dependencies.

Install using:

```bash
pip install -r requirements.txt
```

## .env

Stores environment variables securely.

Example:

```env
GROQ_API_KEY=your_api_key_here
```

---

# Installation

## Clone Repository

```bash
git clone <repository_url>
```

## Create Virtual Environment

```bash
python -m venv venv
```

## Activate Environment

Windows

```bash
venv\Scripts\activate
```

Linux/macOS

```bash
source venv/bin/activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Add API Key

Create `.env` and add:

```env
GROQ_API_KEY=your_api_key
```

---

# Running the Project

```bash
python voice_chatbot.py
```

---

# Internal Working

1. User speaks into the microphone.
2. SpeechRecognition converts speech into text.
3. The text is sent to the Groq LLM.
4. Groq generates a response.
5. The response is passed to the TTS module.
6. Audio is generated and played to the user.

Workflow:

```
User
 ↓
Microphone
 ↓
Speech-to-Text
 ↓
Prompt
 ↓
Groq LLM
 ↓
AI Response
 ↓
Text-to-Speech
 ↓
Speaker
```

---

# Advantages

- Easy to understand
- Modular code
- Secure API handling
- Supports voice interaction
- Easy to extend

---

# Challenges Faced

- Microphone permission issues
- Delays in speech recognition
- TTS playback interruptions
- Managing continuous conversations
- Handling long responses

---

# Future Improvements

- Wake word detection
- Conversation memory
- Offline Speech-to-Text
- Offline Text-to-Speech
- Multiple AI models
- GUI
- Chat history
- Multi-language support

---

# Learning Outcomes

This project helped in learning:

- Python project structure
- Working with APIs
- LangChain basics
- Groq integration
- Prompt engineering
- Speech-to-Text
- Text-to-Speech
- Environment variables
- Building an end-to-end voice assistant

---

# Troubleshooting

## Microphone not detected
- Check microphone permissions.
- Verify the default recording device.

## No voice output
- Ensure the TTS library is installed.
- Check speaker volume.
- Verify that audio playback is working.

## Invalid API Key
- Confirm that the `.env` file exists.
- Verify the API key.

---

# Requirements

- Python 3.10+
- Internet connection
- Groq API Key
- Working microphone
- Speakers or headphones

---

# Author

**Urooj Junaid**

Developed as part of learning AI chatbot development, prompt engineering, and voice-based conversational AI using Python and the Groq API.

