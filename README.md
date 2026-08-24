# 🎓 StudyMate AI

A beginner-friendly local AI study assistant built using **Python, Streamlit, Ollama, and Gemma 3:1B**.

## 📌 Project Overview

StudyMate AI is a simple AI-powered chatbot designed to help students learn and understand different concepts.

The application allows users to:

- 💬 Ask questions and have an AI conversation
- 📚 Select a subject
- 🎯 Select a difficulty level
- 🧠 Get concept explanations
- 📝 Generate quiz questions
- 📋 Get study tips
- 🗑️ Clear the conversation

The AI model runs locally using **Ollama**, making this a simple local AI application without requiring an external AI API.

---

## ✨ Features

### 💬 Interactive Chat
Users can enter questions and receive responses from the local AI model.

### 📚 Subject Selection
Users can select subjects such as:

- Artificial Intelligence
- Machine Learning
- Python
- Computer Networks
- Operating Systems
- Database Management Systems

### 🎯 Difficulty Levels

Users can choose:

- Beginner
- Intermediate
- Advanced

### 🧠 Explain a Concept
Generates an explanation of an important concept based on the selected subject and difficulty.

### 📝 Create a Quiz
Generates five quiz questions with answers.

### 📋 Study Tips
Provides useful study tips based on the selected subject.

### 🗑️ Clear Chat
Allows users to clear the current conversation.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Application development |
| Streamlit | Web user interface |
| Ollama | Local AI model runtime |
| Gemma 3:1B | Local language model |

---

## 🤖 Ollama Model

This project uses:

**Gemma 3:1B**

Gemma 3:1B is a lightweight language model that can be run locally using Ollama.

---

## 🔄 How the Application Works

The application follows this workflow:

```text
User
  ↓
Streamlit Interface
  ↓
Python Application
  ↓
Ollama
  ↓
Gemma 3:1B
  ↓
AI Generated Response
  ↓
Streamlit Interface
  ↓
User
