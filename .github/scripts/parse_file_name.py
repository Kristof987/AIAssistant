import re

def extract_file_name(review_file):
    match = re.search(r'tmp/(.*)_tmp_llm_review.*\.txt$', review_file)
    if match:
        print(match.group(1))
        return match.group(1)
    return None