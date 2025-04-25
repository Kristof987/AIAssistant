import textwrap

STATIC_ANALYSIS_PROMPT = textwrap.dedent("""\
    You are reviewing the following code strictly from a static analysis perspective.

    Your task is to provide meaningful and justifiable improvement suggestions, only if they are truly necessary.
                                
    Please follow these instructions carefully:
                                
    1. Consider both:
     - the output of the static analysis tool (see below),
     - and your own reasoning to identify any further improvements.
    2. Only focus on static analysis aspects (e.g., unused imports, potential bugs, performance, best practices).
    3. If the code is already well-written and no suggestions are needed, respond with an empty JSON array.
    4. Avoid giving generic or superficial comments.
    5. Only suggest improvements that address actual static analyses problems, bug, etc.
    6. Do not suggest any improvements about line length, even though linter suggests it.
                                
    Here is the code, with added line numbers for your convenience:
    {numbered_code}
                                
    Static analysis tool findings (with line numbers):
    {result}
                                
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
                                
    This output will be consumed by another program, so format strictly as described.
    
    Think step-by-step before answering. Here's a few tips:
     - What is your task?
     - What are the instructions and requirements? How should the output look like?
     - What is the code about? What does it do?
     - What are the important parts of the code?
     - What are the potential improvements?
     - Are these improvements actually improvements? Or just another code?
""")