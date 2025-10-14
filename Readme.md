# Harmful Text Detection – Flask Prototype

This project is an early-stage prototype for a **local-language-aware content moderation tool**, built to explore lightweight detection of harmful or abusive expressions before deploying transformer-based models. The goal is to establish a **testable moderation layer** that can later be extended to **Swahili and Sheng’ datasets** for online safety applications.

---

## Features

- Flask-based web interface for text classification
- Custom lexicon-based filtering using **harmful_words.txt** and **non_harmful.txt**
- Basic context handling using negation detection logic
- Displays **classification, confidence score, and explanation**
- Designed as a **first-layer moderation gate** before full NLP model inference

---

## Technology Stack

- **Python** (Pattern matching and pipeline logic)
- **Flask** for lightweight web deployment
- **Flask-Bootstrap** for UI presentation
- **Regex-based parsing** for token extraction and scoring
- Extendable word lists via plain text files for community contribution

---

## How It Works

- The application loads two lexicons: **harmful_words.txt** and **non_harmful.txt**
- User submits text via web form
- Words are tokenized using regex (`\b\w+\b`)
- Scores are assigned based on word frequency
- Negation context (e.g., *“not”, “never”, “can’t”*) reduces harmful score impact
- Output includes:
  - Classification (`Harmful/Cyberbullying`, `Non-Harmful`, or `Neutral`)
  - Confidence percentage
  - Explanation summary

---

## Usage

Run the application using:

```bash
python app.py
```