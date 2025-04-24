import subprocess
import sys

def main():
    agent_list = sys.argv[1]
    json_file_path = sys.argv[2]
    excluded_files = sys.argv[3]
    changed_files = sys.argv[4]

    subprocess.run(["python", ".github/scripts/chatgpt_review.py", agent_list, json_file_path, excluded_files, changed_files])


if __name__ == "__main__":
    main()