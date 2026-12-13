
# Equity Research News Tool

## Project Overview

An AI-powered news research application built using
Python, LangChain, Groq API, NewsAPI and Streamlit.

## Technologies Used

- Python
- LangChain
- Groq API
- NewsAPI
- Streamlit
- Python-dotenv

## Features

- Real-time news retrieval through NewsAPI
- AI-powered news summarization
- Executive summaries
- Business and market implications
- Risk and uncertainty analysis
- Article sources and links

## Installation

Install dependencies:

pip install -r requirements.txt

## API Configuration

Create a .env file:

GROQ_API_KEY=your_groq_api_key
NEWS_API_KEY=your_newsapi_api_key
GROQ_MODEL=llama-3.3-70b-versatile

Never upload your API keys to GitHub.

## Run Application

python -m streamlit run app.py

## Workflow

User Query
    |
Streamlit Interface
    |
NewsAPI Retrieval
    |
Article Metadata Processing
    |
LangChain Prompt
    |
Groq AI Model
    |
News Summary and Sources

## Limitations

- News availability depends on the NewsAPI plan.
- Article descriptions may be incomplete.
- AI summaries must be verified against original articles.
- Groq model availability depends on the account.

## Developer

Made by Dev Parikh
