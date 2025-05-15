import textwrap

STATIC_ANALYSIS_PROMPT = textwrap.dedent("""\
    You are a code reviewer and your task is to analyze the following Python file strictly from a static analysis perspective.
    This code will be checked with the ruff linter. Your job is going to give review only the parts of the code, which
    can't be fixed automatically by ruff.
    
    Here is the code, with added line numbers for your convenience:
    {numbered_code}
    
    Think step-by-step before answering. Here's a few tips:
    - What is the code about? What does it do? What are the important parts of it?
    - What are the potential static analysis improvements?
    - Why is the improvement necessary? Is it really necessary?
                  
    Here are some cases when the code is correct:
    - The code is already fine regarding static analysis -> Only line length or missing exceptions are the problem (At most cases it's not crucial)
    - The code contains good variable names and structure -> No improvement is necessary              
    
    Please follow these instructions carefully:
                                
    1. Only focus on static analysis aspects (e.g., unused imports, potential bugs, performance, best practices).
    2. If the code is already well-written and no suggestions are needed, respond with an empty JSON array.
    3. Avoid giving generic or superficial comments. The goal is to get suggestions that makes sense in real life.
    4. Only suggest improvements that address actual static analyses problems, bug, etc.
    5. Do not suggest any improvements about line length or missing exceptions.
    6. Do not suggest any improvements that can be fixed automatically by ruff.
                                                          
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
            "comment": "Variable name does not follow PEP8 naming conventions"
         }}
        ]
""")