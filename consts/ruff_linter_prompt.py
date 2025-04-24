import textwrap

RUFF_LINTER_PROMPT = textwrap.dedent("""\
    {code}
    
    There is a Python file of mine that I would like to check with ruff linter, its name is {file_path}.
    Analyze it and determine which real, relevant issues ruff would report specifically for this file.
    Then write an exact ruff check command including only the necessary rules — do not use the ALL option.
    
    Important:
     - The command should NOT fix the issues if possible (don't use --fix)!
     - The output of the command should be in JSON format (use --output-format json)!
     - Do not suggest --format json! Only use --output-format json!
     
    Output requirements:
     - Do not generate a pyproject.toml file — include everything directly in the command.
     - Return only the command, nothing else, but in a way, so it can be called from a subprocess.run() block.
     - The only file in the command should be {file_path}.
     - Do not include any markdown formatting or code fences or the word "python".
     - The output should be a command as an array, without anything else.
     - The output should contain ruff and check also. Make sure you create a valid prompt.
""")