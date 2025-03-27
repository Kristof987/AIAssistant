import subprocess
import sys

def main():
    file_path = sys.argv[1]
    code = sys.argv[2]
    agent_type = sys.argv[3]

    subprocess.run(["python", ".github/scripts/chatgpt_review.py", file_path, code, agent_type])


if __name__ == "__main__":
    main()