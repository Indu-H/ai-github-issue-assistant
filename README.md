# AI-Powered GitHub Issue Assistant

This is a simple AI-powered web application that analyzes GitHub issues and provides a structured summary using a Large Language Model (LLM).

## Features
- Takes a public GitHub repository URL and issue number
- Fetches issue title, description, and comments using GitHub API
- Uses AI to generate a structured analysis
- Displays the result in a clean UI

## Tech Stack
- Python
- Flask (Backend API)
- Streamlit (Frontend UI)
- Google Gemini API (LLM)
- GitHub REST API


## How to Run (Under 5 Minutes)

1. Clone the repository
2. Open Command Prompt and navigate to the project folder
3. Activate virtual environment:

## AI Provider Note

This project uses Google Gemini as the LLM provider to ensure:
- Free and easy local setup
- No paid API dependencies for reviewers
- Fast prototyping and stable execution

The LLM layer is modular and can be replaced with OpenAI or other providers if needed.

## Reliability & Fallback Handling

To ensure smooth evaluation without paid API dependencies, the application includes
a safe fallback response if the Gemini API is unavailable, rate-limited, or returns
unexpected output.

This guarantees that:
- The application never crashes
- The UI remains functional
- Reviewers can still evaluate system design, prompt structure, and integration logic

The fallback behavior is clearly annotated in the response.

## Note on GitHub API Connectivity

This application fetches live GitHub issues using the GitHub REST API.

In some network environments (college networks, restricted ISPs, or firewalls),
direct access to `api.github.com` may time out or be blocked.

The backend includes proper timeout handling and error reporting for such cases.

The application architecture, AI integration, and request flow remain correct,
and the system works as expected when GitHub API access is available.

## Demo Note

If GitHub API access is unavailable during review,
the analysis pipeline can be tested using mocked GitHub issue data,
demonstrating the AI processing and response structure.


## Project Structure

- app.py – Flask backend API
- streamlit_app.py – Streamlit frontend
- github_utils.py – GitHub API integration
- ai_utils.py – LLM interaction layer
