import os
import requests
import json

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
GITHUB_REPO = os.getenv("GITHUB_REPOSITORY")
PR_NUMBER = os.getenv("GITHUB_EVENT_PATH", "").split("/")[-1]

HEADERS = {
    "Authorization": f"Bearer {GITHUB_TOKEN}",
    "Accept": "application/vnd.github.v3+json",
}

def get_changed_files():
    """Lekéri a PR-ban módosított fájlokat."""
    url = f"https://api.github.com/repos/{GITHUB_REPO}/pulls/{PR_NUMBER}/files"
    response = requests.get(url, headers=HEADERS)
    response.raise_for_status()
    return [file["filename"] for file in response.json()]

def get_file_content(filename):
    """Lekéri egy adott fájl tartalmát."""
    url = f"https://api.github.com/repos/{GITHUB_REPO}/contents/{filename}"
    response = requests.get(url, headers=HEADERS)
    response.raise_for_status()
    return requests.get(response.json()["download_url"]).text

def get_chatgpt_suggestions(code):
    """Elküldi a kódot ChatGPT-nek és visszakapja a javaslatokat."""
    url = "https://api.openai.com/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {OPENAI_API_KEY}",
        "Content-Type": "application/json",
    }
    data = {
        "model": "gpt-4",
        "messages": [
            {"role": "system", "content": "You are a professional code reviewer."},
            {"role": "user", "content": f"Please review this code and provide improvement suggestions:\n\n{code}"}
        ]
    }
    response = requests.post(url, headers=headers, json=data)
    response.raise_for_status()
    return response.json()["choices"][0]["message"]["content"]

def post_comment_on_pr(comment):
    """PR-hoz fűz egy kommentet a ChatGPT javaslataival."""
    url = f"https://api.github.com/repos/{GITHUB_REPO}/issues/{PR_NUMBER}/comments"
    data = {"body": comment}
    response = requests.post(url, headers=HEADERS, json=data)
    response.raise_for_status()

def main():
    files = get_changed_files()
    comments = []

    for file in files:
        print(f"Reviewing file: {file}")
        code = get_file_content(file)
        suggestions = get_chatgpt_suggestions(code)
        comments.append(f"### Review for `{file}`\n\n{suggestions}")

    if comments:
        post_comment_on_pr("\n\n".join(comments))

if __name__ == "__main__":
    main()
