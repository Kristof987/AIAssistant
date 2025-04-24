import sys
import subprocess
import os
import json

from langchain_community.chat_models import ChatOpenAI
from langchain.chains import ConversationChain

current_dir = os.path.dirname(__file__)
root_path = os.path.abspath(os.path.join(current_dir, "..", ".."))
sys.path.append(root_path)

from consts.static_analysis_prompt import STATIC_ANALYSIS_PROMPT
from consts.ruff_linter_prompt import RUFF_LINTER_PROMPT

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

def run_ruff_linter(code, file_path):
    llm = ChatOpenAI(model_name="gpt-4o-mini", api_key=OPENAI_API_KEY)
    conversation = ConversationChain(
        llm=llm
    )

    prompt = RUFF_LINTER_PROMPT.format(
        code = code,
        file_path = file_path
    )

    print("Response: ")

    response = conversation.run(prompt)
    command_list = json.loads(response)

    print(command_list)

    result = subprocess.run(command_list, capture_output=True, text=True)
    print(result.stdout.strip())
    return result.stdout.strip()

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
                        json_content = run_ruff_linter(code, changed_file)

                        result = subprocess.run(["python", ".github/scripts/static_analysis.py", changed_file, json_content], capture_output=True, text=True)
                        print("debug: static analysis result")
                        print(result.stdout.strip())

                        prompt = STATIC_ANALYSIS_PROMPT.format(
                            numbered_code = numbered_code,
                            result = result.stdout.strip()
                        )

                        response = conversation.run(prompt)
                        file_path = "tmp/" + changed_file + "_tmp_llm_review_static_analysis.txt"
                        os.makedirs(os.path.dirname(file_path), exist_ok=True)

                        with open(file_path, "w") as file:
                            file.write(response)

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