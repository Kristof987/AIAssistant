import textwrap

OPTIMALITY_PROMPT = textwrap.dedent("""\
    You are reviewing the following code strictly from optimality perspective.
    Your task is to provide meaningful and justifiable improvement suggestions, only if they are truly necessary.

    Here is the code, with added line numbers for your convenience:
    {numbered_code}

    Think step-by-step before answering. Here are a few tips but feel free to use your own ideas as well! Answer these questions!
    - What is the code about? What does it do? What are the important parts of it?
    - What are the potential doc comment improvements?
    - Why is the improvement necessary? Is it really necessary?

    Here are some cases when the code is correct:
    - Memory usage/time complexity is not a problem -> No need for improvement
    - There are not any reduntant operations in code -> No need for improvement

    Please follow these instructions carefully:

    1. Only focus on optimality.
    2. This means, do not do changes that alter the code logic, but only improve the code structure.
    3. If the code is already correct regarding optimality and no suggestions are needed, return with empty JSON array.
    4. Avoid giving generic or superficial suggestions. The goal is to get suggestions that makes sense in real life.

    Return your suggestions in the following exact JSON format, as a single JSON array of objects:
        The necessary suggestions are:
        [
         {{
            "line": line_number,
            "comment": "your suggestion",
            "new_code": "the code with added doc comments"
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
            "comment": "Redundant operation, you can return the value directly",
         }}
        ]
""")