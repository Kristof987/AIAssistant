import sys
import re

def extract_between_tmp_and_llm(path):
    match = re.search(r'^tmp/(.*)_tmp_llm_review_.*\.txt$', path)
    if match:
        print(match.group(1))
    else:
        print("")  # or sys.exit(1)

if __name__ == "__main__":
    extract_between_tmp_and_llm(sys.argv[1])