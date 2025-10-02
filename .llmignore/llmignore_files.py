import consts
import json
import os

#test message
#Store files that should be ignored by the AIAssistant tool in .llmignore/llmignore_files.txt
#Same rules apply as in a .gitignore file:
#1. You do not have to add files already existing in the .gitignore file
#2. Please add the relative path of the file from the root directory of the repository
#3. If a file/folder is not present in the repository, the AIAssistant tool will ignore it
#4. If you want to ignore all files in a directory (and in all its subdirectories), add the relative path of the directory and after "/" (e.g. folder/)
#5. If a file/folder appears with the same name in multiple directories, and you do not need LLM to check it, use "^^" before and after the given name (e.g. ^^folder^^ or ^^file.py^^)

#TODO: Complete all rules for ignoring files
#TODO: Rule 5
#TODO: Check every line occurs only once
root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

#main function: iterate through files:
def list_ignore_files(ignore_file):
     files_to_ignore = []
     #print("Root dir:" + root_dir)
     #print("Ignore file:" + ignore_file)
     with open(ignore_file, "r") as llmignore_file:
          for file in llmignore_file:
               if file and not file.startswith("#"):
                    if file.strip().endswith("\\") or file.strip().endswith("/"):
                         actual_file_name = root_dir + "/"
                         #print("Case 1: " + actual_file_name)
                         for root, dirs, files in os.walk(actual_file_name):
                              for actual_sub_file in files:
                                   #full_path = os.path.join(root, actual_sub_file)
                                   #print("Case 1b: " + full_path)
                                   files_to_ignore.append(actual_sub_file)
                    elif file.strip().startswith("*."):
                         parsed_file_name = file.strip()[2:]
                         #print("Parsed name:" + parsed_file_name)
                         for root, dirs, files in os.walk(root_dir):
                              for actual_sub_file in files:
                                   if actual_sub_file.endswith(parsed_file_name):
                                        #full_path = os.path.join(root, actual_sub_file)
                                        #print(full_path)
                                        files_to_ignore.append(actual_sub_file)
                    else:
                         files_to_ignore.append(file.strip())
     #print(files_to_ignore)
     return files_to_ignore

def merge_lists(llm_list, git_list):
     return llm_list + git_list

def main():
     llm_ignore_list = list_ignore_files(root_dir + consts.LLMIGNORE_TXT_FILE)
     #gitignore_list = list_ignore_files(root_dir + consts.GITIGNORE_FILE)

     #merged_list = merge_lists(llm_ignore_list, gitignore_list)

     filtered_list = [item for item in llm_ignore_list if "/.git\\" not in item and not item.endswith("\AIAssistant/") and not item.endswith("\\AIAssistant\\.env")]

     #for file_path in filtered_list:
          #if not os.path.isfile(file_path):
               #print("Not a file: " + file_path)

     print(' '.join(filtered_list))
     return json.dumps(filtered_list)

if __name__ == "__main__":
    result = main()
    #print(f"::set-output name=script_result::{result}")
