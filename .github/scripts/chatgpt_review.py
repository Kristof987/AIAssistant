import os
import requests
import json

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
GITHUB_REPO = os.getenv("GITHUB_REPOSITORY")
PR_NUMBER = os.getenv("GITHUB_REF").split("/")[-1]

HEADERS = {
    "Authorization": f"Bearer {GITHUB_TOKEN}",
    "Accept": "application/vnd.github.v3+json",
}


def get_chatgpt_suggestions(code):
    """Send code to ChatGPT and get suggestions."""
    url = "https://api.openai.com/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {OPENAI_API_KEY}",
        "Content-Type": "application/json",
    }
    data = {
        "model": "gpt-4",
        "messages": [
            {"role": "system", "content": "You are a professional code reviewer."},
            {"role": "user", "content": f"Please review this code and suggest improvements:\n\n{code}"}
        ],
        "temperature": 0.7
    }
    response = requests.post(url, headers=headers, json=data)

    # Ensure the response is valid
    if response.status_code != 200:
        print(f"Error: OpenAI API returned {response.status_code}: {response.text}")
        return f"Error: Unable to get ChatGPT review (status {response.status_code})."

    response_json = response.json()
    print(response_json)
    # Check if 'choices' key exists and has content
    if "choices" in response_json and len(response_json["choices"]) > 0:
        return response_json["choices"][0]["message"]["content"]
    else:
        print(f"Unexpected API response format: {response_json}")
        return "Error: ChatGPT did not return any suggestions."


def post_comment_on_pr(comment):
    """Post a comment on the PR with ChatGPT suggestions."""
    url = f"https://api.github.com/repos/{GITHUB_REPO}/issues/{PR_NUMBER}/comments"
    data = {"body": comment}
    response = requests.post(url, headers=HEADERS, json=data)

    if response.status_code == 201:
        print("Comment posted successfully.")
    else:
        print(f"Failed to post comment: {response.status_code}, {response.text}")


def main():
    """Main function to get code suggestions and post comments."""
    sample_code = """def hello():\n    print('Hello, world!')"""  # Replace with real PR changes
    review = get_chatgpt_suggestions(sample_code)
    post_comment_on_pr(review)


if __name__ == "__main__":
    main()
