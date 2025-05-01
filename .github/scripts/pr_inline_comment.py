import os
import glob
import json
import re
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
commit = repo.get_commit(pr.head.sha)

def comment_on_pr():
    for name in os.listdir("tmp/.github"):
        full_path = os.path.join("tmp/.github", name)
        print("📄" if os.path.isfile(full_path) else "📁", full_path)

    for file_path in glob.glob("tmp/*_tmp_llm_review*.txt"):
        print("file: ")
        print(file_path)
        with open(file_path, "r") as file:
            content = file.read()
            json_data = json.loads(content)

            match = re.search(r'^tmp/(.*)_tmp_llm_review_.*\.txt$', file.name)

            for entry in json_data:
                line = entry.get("line")
                comment = entry.get("comment")
                print(f"  Line {line}: {comment}")

                pr.create_review_comment(
                    body=comment,
                    commit=commit,
                    path=match.group(1),
                    line=line
                )

comment_on_pr()