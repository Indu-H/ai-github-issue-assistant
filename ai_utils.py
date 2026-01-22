import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

def analyze_issue(issue_data):
    if not GEMINI_API_KEY:
        return fallback_response("Missing GEMINI_API_KEY")

    prompt = f"""
You are an AI assistant that analyzes GitHub issues.

Issue Title:
{issue_data['title']}

Issue Description:
{issue_data['body']}

Comments:
{issue_data['comments']}

Return ONLY valid JSON in this format:
{{
  "summary": "",
  "type": "",
  "priority_score": "",
  "suggested_labels": [],
  "potential_impact": ""
}}
"""

    url = (
        "https://generativelanguage.googleapis.com/v1beta/models/"
        "gemini-pro:generateContent?key=" + GEMINI_API_KEY
    )

    payload = {
        "contents": [{"parts": [{"text": prompt}]}]
    }

    try:
        response = requests.post(url, json=payload, timeout=30)
        response.raise_for_status()
        data = response.json()

        # Gemini response safety
        text = (
            data.get("candidates", [{}])[0]
                .get("content", {})
                .get("parts", [{}])[0]
                .get("text", "")
        )

        if not text:
            return fallback_response("Empty Gemini response")

        return json.loads(text)

    except Exception as e:
        return fallback_response(str(e))


def fallback_response(reason):
    return {
        "summary": "Sample AI-generated issue analysis (fallback mode).",
        "type": "bug",
        "priority_score": "3 - moderate impact",
        "suggested_labels": ["bug", "triage"],
        "potential_impact": "May affect a subset of users under specific conditions.",
        "note": f"Fallback used due to: {reason}"
    }
