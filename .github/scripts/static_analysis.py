import json
import sys

def do_static_analysis(json_content, file_path):
    bugs = []

    for entry in json_content:
        if entry["filename"].endswith("AIAssistant/" + file_path) or entry["filename"].endswith("AIAssistant\\" + file_path):
            if "fix" in entry and entry["fix"] is not None and "message" in entry["fix"]:
                bugs.append(f"{entry['fix']['message']} from line {entry['fix']['edits'][0]['location']}")
            elif "fix" in entry and entry["fix"] is None:
                bugs.append(f"{entry['message']}")

    return bugs

def main():
    file_path = sys.argv[1]
    json_file_path = sys.argv[2]

    with open(json_file_path, "r", encoding="utf-8") as f:
        json_content = json.load(f)

    output = do_static_analysis(json_content, file_path)
    print(output)

if __name__ == "__main__":
    main()