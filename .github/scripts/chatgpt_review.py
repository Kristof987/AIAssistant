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

def is_excluded(file_path, excluded_files_list):
    if file_path in excluded_files_list:
        return True
    else :
        return False

def get_content(file_path):
    with open(file_path, "r") as file:
        content = file.read()
    return content

def get_chatgpt_suggestions(agents, json_file_path, excluded_files, changed_files):

    agents_list = agents.split()
    excluded_files_list = excluded_files.split()
    changed_files_list = changed_files.split()

    llm = ChatOpenAI(model_name="gpt-4o-mini", api_key=OPENAI_API_KEY)
    conversation = ConversationChain(
        llm=llm
    )

    for changed_file in changed_files_list:
        if is_excluded(changed_file, excluded_files_list):
            print(f"File {changed_file} is excluded from review, moving to next changed file.")
        else:
            print(f"File {changed_file} is included in review, proceeding with review.")

            code = get_content(changed_file)

            numbered_code = write_number_before_line(code)
            for agent_type in agents_list:
                match agent_type:
                    case "DOC_COMMENT":
                        response = conversation.run(f"Review the following code and suggest improvements regarding doc comments:\n\n{numbered_code}\n\n "
                                             f"It is important to only review that the code contains the necessary doc comments, and if not, write doc comments!"
                                             f"If it contains enough comments, and the existing comments are correct, please write 'No suggestions needed'.")
                        file_path = "tmp/" + changed_file + "_tmp_llm_review_doc_comment.txt"

                        os.makedirs(os.path.dirname(file_path), exist_ok=True)

                        with open(file_path, "w") as file:
                            file.write(response)
                    case "REFACTOR":
                        response = conversation.run(f"Review the following code and suggest improvements regarding refactoring:\n\n{numbered_code}\n\n "
                                                f"It is important to only review the code regarding refactoring!"
                                                f"If the code is already well refactored, please write 'No suggestions needed'.")
                        file_path = "tmp/" + changed_file + "_tmp_llm_review_refactor.txt"

                        os.makedirs(os.path.dirname(file_path), exist_ok=True)

                        with open(file_path, "w") as file:
                            file.write(response)
                    case "STATIC_ANALYSIS":
                        result = subprocess.run(["python", ".github/scripts/static_analysis.py", changed_file, json_file_path], capture_output=True, text=True)

                        response = conversation.run(f"Review the following code and suggest improvements regarding static analysis in JSON format, see down:\n\n{numbered_code}\n\n "
                                                    f"The code has already been inspected by a static analysis tool. Here you can see what the tool found and in which line: {result.stdout.strip()}"
                                                    f"The suggestions should contain the static analysis tool suggestions and also your own suggestions (if you found)"
                                                    f"It is important to only review the code regarding static analysis!"
                                                    f"If the code is already well written, please write 'No suggestions needed'."
                                                    f"Return only valid JSON without Markdown formatting or explanation. Do not use triple backticks (```), and do not add any text before or after the JSON."
                                                    f"Write all of the suggestions into the following json format:"
                                                    '''{
                                                    'line': line_number,
                                                    'comment': your_review_comment
                                                    }'''
                                                    "It is very critical that you answer only as the above object and JSON stringify it as a single string."
                                                    "Don't include any other verbose explanations and don't include the markdown syntax anywhere.")

                        file_path = "tmp/" + changed_file + "_tmp_llm_review_static_analysis.txt"

                        os.makedirs(os.path.dirname(file_path), exist_ok=True)

                        with open(file_path, "w") as file:
                            file.write(response)
    print("test message")

def write_number_before_line(code):
    numbered_lines = [
        f"{i + 1}: {line}" for i, line in enumerate(code.splitlines())
    ]

    output = "\n".join(numbered_lines)
    return output

def main():

    agents = sys.argv[1]
    json_file_path = sys.argv[2]
    excluded_files = sys.argv[3]
    changed_files = sys.argv[4]
    get_chatgpt_suggestions(agents, json_file_path, excluded_files, changed_files)

if __name__ == "__main__":
    main()