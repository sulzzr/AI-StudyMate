# AI StudyMate 📚
![AI StudyMate Homepage](assets/home.webp)
AI StudyMate is an intelligent PDF-based study assistant designed to help students understand, summarize, and review educational materials using artificial intelligence.

## ✨ Features

- Upload and extract text from PDF documents.
- Ask questions about uploaded study materials.
- Generate intelligent summaries.
- Generate multiple-choice quizzes with 5, 10, or 15 questions.
- Check quiz answers and display scores.
- Retry quizzes.
- Support both Arabic and English.

## 🛠️ Technologies

- Python
- Streamlit
- Ollama
- Qwen 3.5 4B
- PyMuPDF

## 🎯 Project Objective

The goal of AI StudyMate is to make studying more interactive, accessible, and efficient by combining document processing with artificial intelligence.

## 🚀 How to Run the Project

### 1. Install the requirements

```bash
pip install -r requirements.txt
```

### 2. Download the AI model

Install Ollama and run:

```bash
ollama pull qwen3.5:4b
```

### 3. Launch the application

```bash
python -m streamlit run main.py
```

## 🌐 Language Support

- Arabic
- English

## 📌 Project Status

The application currently runs locally using Ollama. No paid AI API is required for its current setup.

## 👨‍💻 Developer

GitHub: [sulzzr](https://github.com/sulzzr)

## Screenshots

### Homepage
![AI StudyMate Homepage](assets/home.webp)

### AI Assistant
![AI Assistant](assets/assistant.png)

### Smart Summary
![Smart Summary](assets/summary.png)

### Smart Quiz
![Smart Quiz](assets/quiz1.png)
![Smart Quiz](assets/quiz2.png)