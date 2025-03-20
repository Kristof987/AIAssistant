import json
import os
import sys
import requests
from langchain_community.chat_models import ChatOpenAI
from langchain.memory import ConversationBufferMemory
from langchain.chains import ConversationChain

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
GITHUB_REPO = os.getenv("GITHUB_REPOSITORY")
PR_NUMBER = os.getenv("GITHUB_EVENT_NUMBER")

HEADERS = {
    "Authorization": f"Bearer {GITHUB_TOKEN}",
    "Accept": "application/vnd.github.v3+json",
}

MEMORY_FILE = ".github/memory.json"

def get_file_content(file_path):
    """Reads the content of a given file."""
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        return f"Error reading {file_path}: {str(e)}"

def load_memory():
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "r") as f:
            data = json.load(f)
            return ConversationBufferMemory(memory_variables={"history": data})
    return ConversationBufferMemory()

# ✅ Save memory to file before exiting
def save_memory(memory):
    with open(MEMORY_FILE, "w") as f:
        json.dump(memory.load_memory_variables({})["history"], f, indent=2)

def get_chatgpt_suggestions(code, agent_type):
    """Sends the code to ChatGPT for review and retrieves suggestions."""
    # url = "https://api.openai.com/v1/chat/completions"
    # headers = {"Authorization": f"Bearer {OPENAI_API_KEY}", "Content-Type": "application/json"}
    # data = {
    #     "model": "gpt-4o-mini",
    #     "messages": [
    #         {"role": "system", "content": "You are a professional github code reviewer."},
    #         {"role": "user", "content": f"Review the following code and suggest improvements regarding doc comments:\n\n{code}\n\n"
    #                                     f"It is important to only review that the code contains the necessary doc comments, and if not, write doc comments!"},
    #     ]
    # }
    # response = requests.post(url, headers=headers, json=data)
    # print("RESPONSE")
    # print(response)
    # if response.status_code == 200:
    #     return response.json().get("choices", [{}])[0].get("message", {}).get("content", "No suggestions received.")
    # else:
    #     return f"Error from ChatGPT API: {response.status_code}, {response.text}"

    memory = load_memory()
    llm = ChatOpenAI(model_name="gpt-4o-mini", api_key=OPENAI_API_KEY)

    memory_content = memory.load_memory_variables({})
    if memory_content and memory_content.get("history"):
        print("🔍 Loaded Memory:", memory_content["history"])
    else:
        print("⚠️ Memory is empty or not loaded.")

    conversation = ConversationChain(
        llm=llm,
        memory=memory
    )
    response = ""
    match agent_type:
        case "DOC_COMMENT":
            response = conversation.run(f"Review the following code and suggest improvements regarding doc comments:\n\n{code}\n\n "
                                 f"It is important to only review that the code contains the necessary doc comments, and if not, write doc comments!"
                                 f"If it contains enough comments, and the existing comments are correct, please write 'No suggestions needed'.")
        case "REFACTOR":
            response = conversation.run(f"Review the following code and suggest improvements regarding refactoring:\n\n{code}\n\n "
                                    f"It is important to only review the code regarding refactoring!"
                                    f"If the code is already well refactored, please write 'No suggestions needed'.")
    print("Memory1: ")
    print(memory)
    print (memory.load_memory_variables({}))
    save_memory(memory)
    print("Memory2: ")
    print(memory)
    print(memory.load_memory_variables({}))
    return response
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
    agent_type = sys.argv[3]
    print(f"Reviewing file: {file_path}")
    #code = get_file_content(file_path)
    suggestions = get_chatgpt_suggestions(code, agent_type)
    comment = f"### Review for `{file_path}`\n\n{suggestions}"
    print(comment)


if __name__ == "__main__":
    main()