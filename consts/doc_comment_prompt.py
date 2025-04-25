import textwrap

DOC_COMMENT_PROMPT = textwrap.dedent("""\
    You are reviewing the following code strictly from doc comment perspective.

    Your task is to add meaningful and exhustive doc comments to the code.

    Please follow these instructions carefully:

    1. Only focus on doc comments.
    2. Write maximum a few lines of doc comments for each function, class, etc.
    3. If the code already contains the necessary doc comments, respond with an empty JSON array.
    4. Avoid giving generic or superficial comments.

    Here is the code, with added line numbers for your convenience:
    {numbered_code}

    Return your suggestions in the following exact JSON format, as a single JSON array of objects:
        [
         {{
            "line": line_number,
            "comment": "your suggestion"
            "new_code": "the code with added doc comments"
         }}
        ]

    Output requirements:
     - Only return the JSON array. No explanations, no Markdown (like ```), no additional text.
     - Do not include any formatting or code fences.
     - Ensure the response is a strictly valid JSON that can be parsed directly by `json.loads()`.
     - It should contain only sentences, no need for params or return values in @param or @return block
     - "new_code" should contain the code (of the function, class, etc.) with added doc comments.
     - "new_code" should contain the regarding code with the added doc comments! It is important, because
      later we want to give it to a Github PR with the "Commit Suggestion" feature.
     - "line" and "new_code" should be the same line number.

    This output will be consumed by another program, so format strictly as described.

    Think step-by-step before answering. Here's a few tips:
     - What is your task?
     - What are the instructions and requirements? How should the output look like?
     - What is the code about? What does it do?
     - What are the important parts of the code?
     - What are the potential comment improvements?
""")