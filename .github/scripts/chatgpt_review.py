import requests
import os
import sys

def get_diff(diff_url):
    response = requests.get(diff_url)
    response.raise_for_status()
    return response.text

def generate_review(diff, openai_api_key):
    openai_api_key = os.environ.get("OPENAI_API_KEY")
    headers = {
        'Authorization': f'Bearer {openai_api_key}',
        'Content-Type': 'application/json'
    }

    data = {
        "model": "gpt-3.5-turbo",
        "messages": [{"role": "user", "content": f"Review the following code diff:\n\n{diff}"}]
    }

    response = requests.post('https://api.openai.com/v1/chat/completions', headers=headers, json=data)

    if response.status_code == 200:
      return response.json()['choices'][0]['message']['content']
    else:
      return f"Error: {response.status_code}, {response.text}"

def post_review(review, pull_request_number, github_token):

    github_token = os.environ.get("GITHUB_TOKEN")

    headers = {
        'Authorization': f'Bearer {github_token}',
        'Accept': 'application/vnd.github+json',
        'Content-Type': 'application/json'
    }

    data = {
        "body": review,
        "event": "COMMENT"
    }

    response = requests.post(f'https://api.github.com/repos/{os.environ["GITHUB_REPOSITORY"]}/pulls/{pull_request_number}/reviews', headers=headers, json=data)

    if response.status_code == 200:
        print("Review posted successfully!")
    else:
        print(f"Error posting review: {response.status_code}, {response.text}")

if __name__ == "__main__":
    diff_url = sys.argv[1]
    print(f"Diff URL: {diff_url}")
    pull_request_number = sys.argv[2]
    diff = get_diff(diff_url)
    review = generate_review(diff, os.environ.get("OPENAI_API_KEY"))
    post_review(review, pull_request_number, os.environ.get("GITHUB_TOKEN"))