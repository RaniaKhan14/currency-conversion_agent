# Currency Conversion Agent

A LangChain-based agent that converts currencies using Groq LLM and a free exchange rate API.

## Features
- Uses Groq (Llama 3.1) for tool calling
- Fetches live conversion rates from ExchangeRate API
- Demonstrates multi‑step tool orchestration

## Setup

1. Clone the repo
2. Install dependencies: `pip install -r requirements.txt`
3. Create a `.env` file with your Groq API key (see `.env.example`)
4. Run: `python currency_converter.py`

## Example

Input: "Convert 10 USD to INR"  
Output: "950.415 INR"

## Technologies
- LangChain
- Groq
- ExchangeRate API