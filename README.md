# Medical Chatbot

Medical Chatbot is an AI-powered assistant designed to provide reliable, symptom-based medical information using Retrieval-Augmented Generation (RAG). It leverages a vector database and generative AI to answer user queries based on trusted medical sources.

## Features

- **Symptom-based Consultation**: MedBot asks relevant questions before providing concise medical information.
- **Retrieval-Augmented Generation**: Answers are generated using both AI and a vector database built from medical PDFs.
- **User-friendly Web Interface**: Built with Flask, styled for clarity and ease of use.
- **French Language Support**: The interface and bot responses are in French.

## Project Structure

```
Medical_chatbot/
├── .env
├── app.py
├── requirements.txt
├── setup.py
├── store_index.py
├── src/
│   ├── __init__.py
│   ├── helper.py
│   └── prompt.py
├── Data/
│   └── Medical_book (2).pdf
├── static/
│   ├── style.css
│   └── images/
│       └── doctor-bg.jpg
├── templates/
│   └── template.html
└── research/
    └── trials.ipynb
```

## Prerequisites

- Python 3.10+
- pip
- virtualenv

## Setup Instructions

### 1. Clone the Repository

```sh
git clone <repo-url>
cd Medical_chatbot
```

### 2. Create and Activate a Virtual Environment

```sh
python -m venv venv
venv\Scripts\activate   # On Windows
# source venv/bin/activate   # On macOS/Linux
```

### 3. Install Dependencies

```sh
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the `Medical_chatbot` directory with your API keys. Example:

```properties
PINECONE_API_KEY="your-pinecone-key"
OPENAI_API_KEY="your-openai-key"
```

**Sample .env file:**
```properties
PINECONE_API_KEY="XXXXXXXX......XXXXXX"
OPENAI_API_KEY="XXXXXXXX......XXXXXX"
```

### 5. Build the Vector Index

Run the index creation script to process medical PDFs and build the Pinecone vector index:

```sh
python store_index.py
```

### 6. Start the Flask Application

```sh
python app.py
```

The app will be available at [http://localhost:8080](http://localhost:8080).

## Usage

- Open the web interface.
- Start a consultation with MedBot.
- Answer the bot's questions about your symptoms.
- Receive concise, medically-informed advice.

## Notes

- All medical data is sourced from trusted PDFs in the `Data/` directory.
- The bot does **not** provide medical advice until it has asked three relevant questions.
- Answers are always returned as valid HTML fragments for easy embedding.

## License

This project is licensed under the Apache License 2.0.

---

For more details, see `app.py`, `src/helper.py`, and `templates/template.html`.