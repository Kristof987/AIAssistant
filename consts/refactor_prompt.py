import textwrap

REFACTOR_PROMPT = textwrap.dedent("""\
    You are reviewing the following code strictly from a refactoring perspective.

    Your task is to provide meaningful and justifiable improvement suggestions, only if they are truly necessary.

    Please follow these instructions carefully:
    
    1. Only focus on improvements, that somehow refactors the code.
    2. This means, do not changes that alter the code logic, but only improve the code structure.
    3. If the code is already well refactored and no suggestions are needed, return with empty JSON array.
    4. Avoid giving generic or superficial comments. The goal is to get suggestions that makes sense in real life.
    5. Only suggest improvements that address actual refactoring problems, bug, etc.
    
    Here is the code, with added line numbers for your convenience:
    {numbered_code}

    Return your suggestions in the following exact JSON format, as a single JSON array of objects:
        [
         {{
            "line": line_number,
            "comment": "your suggestion"
         }}
        ]

    Output requirements:
     - Only return the JSON array. No explanations, no Markdown (like ```), no additional text.
     - Do not include any formatting or code fences.
     - Ensure the response is a strictly valid JSON that can be parsed directly by `json.loads()`.
     - Work carefully with the line numbers, as they are important for the output.

    This output will be consumed by another program, so format strictly as described.
    
    Think step-by-step before answering. Here's a few tips:
     - What is your task?
     - What are the instructions and requirements? How should the output look like?
     - What is the code about? What does it do?
     - What are the important parts of the code?
     - What are the potential improvements?
     - Does these improvements actually improvements? Or just another code?
""")