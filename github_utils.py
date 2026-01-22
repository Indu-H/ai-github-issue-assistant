import requests

def fetch_github_issue(repo_url, issue_number):
    repo_path = repo_url.replace("https://github.com/", "")
    api_url = f"https://api.github.com/repos/{repo_path}/issues/{issue_number}"

    headers = {
        "User-Agent": "AI-GitHub-Issue-Assistant",
        "Accept": "application/vnd.github.v3+json"
    }

    try:
        response = requests.get(api_url, headers=headers, timeout=10)
        response.raise_for_status()
        issue = response.json()

        comments_response = requests.get(
            issue["comments_url"],
            headers=headers,
            timeout=10
        )
        comments_response.raise_for_status()
        comments = comments_response.json()

        return {
            "title": issue.get("title", ""),
            "body": issue.get("body", "") or "",
            "comments": [c.get("body", "") for c in comments]
        }

    except requests.exceptions.RequestException as e:
        raise Exception(f"GitHub API error: {str(e)}")
