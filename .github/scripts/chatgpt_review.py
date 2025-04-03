import sys
import subprocess
import os
from langchain_community.chat_models import ChatOpenAI
from langchain.chains import ConversationChain

import numpy

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
GITHUB_REPO = os.getenv("GITHUB_REPOSITORY")
PR_NUMBER = os.getenv("GITHUB_EVENT_NUMBER")

HEADERS = {
    "Authorization": f"Bearer {GITHUB_TOKEN}",
    "Accept": "application/vnd.github.v3+json",
}

def get_chatgpt_suggestions(code, agent_type, file_path, json_file_path):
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

    llm = ChatOpenAI(model_name="gpt-4o-mini", api_key=OPENAI_API_KEY)
    conversation = ConversationChain(
        llm=llm
    )
    response = ""
    numbered_code = write_number_before_line(code)
    match agent_type:
        case "DOC_COMMENT":
            response = conversation.run(f"Review the following code and suggest improvements regarding doc comments:\n\n{numbered_code}\n\n "
                                 f"It is important to only review that the code contains the necessary doc comments, and if not, write doc comments!"
                                 f"If it contains enough comments, and the existing comments are correct, please write 'No suggestions needed'.")
        case "REFACTOR":
            response = conversation.run(f"Review the following code and suggest improvements regarding refactoring:\n\n{numbered_code}\n\n "
                                    f"It is important to only review the code regarding refactoring!"
                                    f"If the code is already well refactored, please write 'No suggestions needed'.")
        case "STATIC_ANALYSIS":
            result = subprocess.run(["python", ".github/scripts/static_analysis.py", file_path, json_file_path], capture_output=True, text=True)

            response = conversation.run(f"Review the following code and suggest improvements regarding static analysis in JSON format, see down:\n\n{numbered_code}\n\n "
                                        f"The code has already been inspected by a static analysis tool. Here you can see what the tool found and in which line: {result.stdout.strip()}"
                                        f"The suggestions should contain the static analysis tool suggestions and also your own suggestions (if you found)"
                                        f"It is important to only review the code regarding static analysis!"
                                        f"If the code is already well written, please write 'No suggestions needed'."
                                        f"Write all of the suggestions into the following json format:"
                                        '''{
                                        'filename': 'file_path,'
                                        'line': line_number,
                                        'comment': your_review_comment
                                        }'''
                                        "It is very critical that you answer only as the above object and JSON stringify it as a single string."
                                        "Don't include any other verbose explanatiouns and don't include the markdown syntax anywhere.")
    return response

    print("test message")

def write_number_before_line(code):
    numbered_lines = [
        f"{i + 1}: {line}" for i, line in enumerate(code.splitlines())
    ]

    output = "\n".join(numbered_lines)
    return output

def main():
    if len(sys.argv) < 2:
        print("No file specified for review.")
        sys.exit(1)

    file_path = sys.argv[1]
    code = sys.argv[2]
    agent_type = sys.argv[3]
    json_file_path = sys.argv[4]
    suggestions = get_chatgpt_suggestions(code, agent_type, file_path, json_file_path)
    comment = f"{suggestions}"
    print(comment)


if __name__ == "__main__":
    main()