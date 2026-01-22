from flask import Flask, request, jsonify
from github_utils import fetch_github_issue
from ai_utils import analyze_issue

app = Flask(__name__)

@app.route("/analyze", methods=["POST"])
def analyze():
    try:
        data = request.json
        issue_data = fetch_github_issue(
            data["repo_url"],
            data["issue_number"]
        )
        analysis = analyze_issue(issue_data)
        return jsonify({"result": analysis})

    except Exception as e:
        return jsonify({
            "result": {
                "error": "Backend crashed",
                "message": str(e)
            }
        }), 500

if __name__ == "__main__":
    app.run(debug=True)
