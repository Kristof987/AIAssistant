import os
from github import Github

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
GITHUB_REPO = os.getenv("GITHUB_REPOSITORY")
PR_NUMBER = os.getenv("GITHUB_EVENT_NUMBER")

print("token: ")
print(GITHUB_TOKEN)

pattern = os.path.join("tmp", "*_tmp_llm_review*.txt")

g = Github(GITHUB_TOKEN)
repo = g.get_repo(GITHUB_REPO)
pr = repo.get_pull(int(PR_NUMBER))

def get_commit_messages():
    commits_array = []

    for commit in pr.get_commits():
        commits_array.append(commit.commit.message)

    print(commits_array)

    return "\n".join(commits_array)