# GenAI API Integration & Token Cost Analysis

A Python project that integrates directly with a Generative AI API using the OpenAI Python SDK. It demonstrates prompt engineering, system instructions, streaming responses, token usage tracking, and API cost estimation.

## Features

- **Direct API Integration:** Connects to a Generative AI model using the OpenAI Python SDK.
- **Prompt Templates:** Uses dynamic prompt templates to customize user requests.
- **System Instructions:** Defines the AI assistant's role and response behavior.
- **Streaming Responses:** Displays generated content progressively as it arrives.
- **Token Analysis:** Tracks input, output, and total token usage.
- **Cost Calculation:** Estimates API costs based on token usage and provider pricing.
- **Input Validation:** Rejects invalid values, negative numbers, NaN, and Infinity.

## Project Structure

```text
week-3/
│
├── main.py
├── cost_calculator.py
├── test_cost_calculator.py
├── stream_test.py
├── requirements.txt
├── .env
└── .gitignore
```

## Requirements

- Python 3.10+
- An API key
- Access to a compatible chat completion model

## Installation

1. Clone the repository:

```bash
git clone "https://github.com/hamzawyNerd/iti-week-03-genai-api.git"
cd week-3
```

2. Create a virtual environment:

```bash
python -m venv .venv
```

3. Activate the virtual environment.

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

## Environment Configuration

Create a `.env` file in the project directory:

```env
OPENAI_API_KEY=your_api_key_here
```

Never commit your API key or share your `.env` file.

## Running the Application

Run the main program:

```bash
python main.py
```

Enter a topic when prompted. The application will:

1. Build a prompt using a template.
2. Send the request to the configured AI model.
3. Display the response using streaming.
4. Extract token usage information.
5. Estimate the API cost if official pricing is configured.

## Cost Calculation

The project calculates the estimated cost using:

```text
Input Cost = (Input Tokens / 1,000,000) × Input Price

Output Cost = (Output Tokens / 1,000,000) × Output Price

Total Cost = Input Cost + Output Cost
```

Prices are expressed in USD per one million tokens.

The input and output prices are intentionally left unconfigured until official provider pricing is available.

## Running Tests

Run the cost calculator tests:

```bash
python test_cost_calculator.py
```

Run the streaming test:

```bash
python stream_test.py
```

The tests cover normal calculations, zero values, invalid types, negative values, NaN, Infinity, and other invalid inputs.

## Technologies Used

- Python
- OpenAI Python SDK
- python-dotenv
- REST API / Chat Completions
- Streaming
- Token Usage Analysis

## Learning Objectives

This project demonstrates practical understanding of:

- Generative AI API integration
- Prompt templates and system messages
- Streaming API responses
- Token economics
- Cost estimation
- Python modular programming
- Input validation and testing

---

**Developed as part of the ITI Generative AI Initiative – Week 03.**
