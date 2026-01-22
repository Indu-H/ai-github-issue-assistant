from flask import Flask, request, jsonify
from github_utils import fetch_github_issue
from ai_utils import analyze_issue

app = Flask(__name__)

@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.json
    repo_url = data["repo_url"]
    issue_number = data["issue_number"]

    issue_data = fetch_github_issue(repo_url, issue_number)
    try:
        analysis = analyze_issue(issue_data)
    except Exception as e:
        analysis = {
            "error": "Analysis failed",
            "message": str(e)
    }


    return jsonify({"result": analysis})

if __name__ == "__main__":
    app.run(debug=True)
