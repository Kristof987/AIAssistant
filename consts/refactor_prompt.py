import textwrap

REFACTOR_PROMPT = textwrap.dedent("""\
    You are reviewing the following code strictly from a refactoring perspective.
    Your task is to provide meaningful and justifiable improvement suggestions, only if they are truly necessary.

    Here is the code, with added line numbers for your convenience:
    {numbered_code}

    Think step-by-step before answering. Here's a few tips:
    - What is the code about? What does it do? What are the important parts of it?
    - What are the potential refactoring improvements?
    - Why is the improvement necessary? Is it really necessary?

    Here are some cases when the code is correct:
    - The current solution is already good enough -> It can be done in a better way but it is not necessary (Example:
        numbers = [1, 2, 3, 4, 5]
        squares = []
        for num in numbers:
            squares.append(num * num)) -> It can be done in two lines instead of four but it is not necessary

    Please follow these instructions carefully:
    
    1. Only focus on improvements, that somehow refactors the code.
    2. This means, do not changes that alter the code logic, but only improve the code structure.
    3. If the code is already well refactored and no suggestions are needed, return with empty JSON array.
    4. Avoid giving generic or superficial comments. The goal is to get suggestions that makes sense in real life.
    5. Only suggest improvements that address actual refactoring problems, bug, etc.

    Return your suggestions in the following exact JSON format, as a single JSON array of objects:
        The necessary suggestions are:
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
     - This output will be consumed by another program, so format strictly as described.
     - After your step-by-step thinking, please respond with the json array, like in this example:
        Here goes your step by step answer....
        The necessary suggestions are:
        [
         {{
            "line": 1,
            "comment": "You should save this in a variable instead of using it directly"
         }}
        ]

""")