import subprocess
import sys

import numpy as np

def main():
    file_path = sys.argv[1]
    code = sys.argv[2]
    agent_type = sys.argv[3]
    json_file_path = sys.argv[4]

    subprocess.run(["python", ".github/scripts/chatgpt_review.py", file_path, code, agent_type, json_file_path])


if __name__ == "__main__":
    main()