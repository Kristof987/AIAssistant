import textwrap

DOC_COMMENT_PROMPT = textwrap.dedent("""\
    You are reviewing the following code strictly from doc comment perspective.
    Your task is to add meaningful and exhustive doc comments to the code.

    Here is the code, with added line numbers for your convenience:
    {numbered_code}

    Think step-by-step before answering. Here are a few tips but feel free to use your own ideas as well!
    - What is the code about? What does it do? What are the important parts of it?
    - What are the potential doc comment improvements?
    - Why is the improvement necessary? Is it really necessary?

    Here are some cases when the code is correct:
    - A function name is self-explanatory -> Doc comment is not necessary (Example: "def get_user_name()")
    - A function does something so simple that it is easy to understand only by reading it -> Doc comment is not necessary (Example: getter-setter functions)
    - A function uses variable names that are self-explanatory -> Doc comment is not necessary (Example: "sum_of_numbers, divided_by_two" - Easy to understand what is happening)

    Please follow these instructions carefully:

    1. Only focus on doc comments.
    2. Write maximum a few lines of doc comments for each function, class, etc.
    3. If the code does not need any doc comments, return with an empty JSON array.
    4. Avoid giving generic or superficial comments. The goal is to get suggestions that makes sense in real life.
    5. If a function name is self-explanatory, skip adding doc comments for it!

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
     - Add the appropriate docstring, but do not include information like return types, parameters, etc.
     - Return the code block with the docstring included.
     - Return it as a single string suitable for GitHub's "Commit Suggestion" feature
     - Do not return with the whole block, only a very few lines including the doc comment, so it is possible to use the "Commit Suggestion" feature
     - Do NOT wrap it in triple backticks or a JSON object.
     - This output will be consumed by another program, so format strictly as described.
     - After your step-by-step thinking, please respond with the json array.
     - Before the json array add the following line: "The necessary suggestions are:"
     - See in this example:
        Here goes your step by step answer....
        The necessary suggestions are:
        [
         {{
            "line": line_number,
            "comment": "This function parses two strings",
            "new_code": "The code with the added doc comment"
         }}
        ]
""")