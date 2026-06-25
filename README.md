# AI Utility API Suite

A FastAPI-based backend project that provides simple AI-style text processing APIs like summarization, translation, and email generation.

---

## Project Description

This project is built using FastAPI to demonstrate backend development skills and API handling. It includes basic AI-like functionalities for processing text.

---

## Features

### 1. Summarization API
- Takes long text as input
- Returns a shortened summary

### 2. Translation API
- Translates text into a selected language using Google Translator

### 3. Email Generation API
- Generates professional or casual email content based on input

---

## Tech Stack

- Python
- FastAPI
- Uvicorn
- deep-translator

---

## Project Structure

ir-infotech-api/
│── main.py
│── venv/

---

## How to Run

### 1. Install dependencies
pip install fastapi uvicorn deep-translator

### 2. Run server
python -m uvicorn main:app --reload

---

## API Documentation

Open browser and go to:
http://127.0.0.1:8000/docs

---

## API Endpoints

- GET /
- POST /summarize
- POST /translate
- POST /generate-email

---

## Example Inputs

### Summarize
{
  "text": "Artificial Intelligence is transforming the world. Machine learning helps systems learn from data. Deep learning is a part of machine learning."
}

### Translate
{
  "text": "Hello, I am learning FastAPI",
  "target_language": "tamil"
}

### Email Generation
{
  "name": "Priya",
  "purpose": "Interview discussion",
  "tone": "formal"
}

---

## Author

Priyadharshini R

---

## Note

This project is for learning and internship evaluation purposes.