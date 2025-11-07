import os
import pandas as pd
import requests
from dotenv import load_dotenv

# Load .env file
load_dotenv()

# Correct way to get API key
API_KEY = os.getenv("OPENROUTER_API_KEY")  # variable name from .env

def analyze_with_ai(df, query):
    """Use OpenRouter GPT model to analyze uploaded data and answer user questions."""
    try:
        if not API_KEY:
            return "⚠️ Missing OpenRouter API key. Please set OPENROUTER_API_KEY in your .env file."

        # Convert small preview of dataset to text
        preview = df.head(10).to_csv(index=False)
        columns = ", ".join(df.columns.tolist())

        # Create prompt for GPT
        prompt = f"""
        You are a professional data analyst.
        The dataset columns are: {columns}.
        Here are 10 sample rows of the dataset:
        {preview}

        User's question: {query}

        Based on the dataset and question, provide a clear, concise analysis using actual values from the data.
        Use tables or bullet points wherever possible. Avoid generic explanations.
        """

        # Call OpenRouter API
        response = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json"
            },
            json={
                "model": "gpt-3.5-turbo",
                "messages": [
                    {"role": "system", "content": "You are InsightGenie, an expert AI business analyst."},
                    {"role": "user", "content": prompt}
                ],
                "temperature": 0.3,
            },
            timeout=30
        )

        if response.status_code != 200:
            return f"⚠️ AI Analysis failed: {response.text}"

        result = response.json()["choices"][0]["message"]["content"]
        return result.strip()

    except Exception as e:
        return f"⚠️ AI Analysis failed: {e}"
