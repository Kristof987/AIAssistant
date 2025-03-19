import os
import sys
import requests

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
GITHUB_REPO = os.getenv("GITHUB_REPOSITORY")
PR_NUMBER = os.getenv("GITHUB_EVENT_NUMBER")

HEADERS = {
    "Authorization": f"Bearer {GITHUB_TOKEN}",
    "Accept": "application/vnd.github.v3+json",
}


def get_file_content(file_path):
    """Reads the content of a given file."""
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        return f"Error reading {file_path}: {str(e)}"


def get_chatgpt_suggestions(code):
    """Sends the code to ChatGPT for review and retrieves suggestions."""
    url = "https://api.openai.com/v1/chat/completions"
    headers = {"Authorization": f"Bearer {OPENAI_API_KEY}", "Content-Type": "application/json"}
    data = {
        "model": "gpt-4o-mini",
        "messages": [
            {"role": "system", "content": "You are a professional github code reviewer."},
            {"role": "user", "content": f"Review the following code and suggest improvements regarding doc comments:\n\n{code}\n\n"
                                        f"It is important to only review that the code contains the necessary doc comments, and if not, write doc comments!"},
        ]
    }
    response = requests.post(url, headers=headers, json=data)
    print("RESPONSE")
    print(response)
    if response.status_code == 200:
        return response.json().get("choices", [{}])[0].get("message", {}).get("content", "No suggestions received.")
    else:
        return f"Error from ChatGPT API: {response.status_code}, {response.text}"


def post_comment_on_pr(comment):
    """Posts a comment on the PR with ChatGPT suggestions."""
    url = f"https://api.github.com/repos/{GITHUB_REPO}/issues/{PR_NUMBER}/comments"
    data = {"body": comment}
    response = requests.post(url, headers=HEADERS, json=data)
    if response.status_code == 201:
        print("Comment posted successfully!")
    else:
        print(f"Failed to post comment: {response.status_code}, {response.text}")


def main():
    if len(sys.argv) < 2:
        print("No file specified for review.")
        sys.exit(1)

    file_path = sys.argv[1]
    code = sys.argv[2]
    print(f"Reviewing file: {file_path}")
    #code = get_file_content(file_path)
    suggestions = get_chatgpt_suggestions(code)
    comment = f"### Review for `{file_path}`\n\n{suggestions}"
    print(comment)


if __name__ == "__main__":
    main()