import textwrap

COMMIT_MESSAGE_PROMPT = textwrap.dedent("""\
    Your job is going to be to decide whether the following commit messages are good or not.
    
    Here are the commit messages:
    {commit_messages}
    
    The main goal is to have commit messages that are clear, concise, and informative.
    They should provide enough context for someone who is not familiar with the codebase to understand the changes made.
    Also, they should follow a common format and style and also be grammatically correct.
    
    Think step-by-step before answering. Here are a few tips but feel free to use your own ideas as well! Answer these questions!
    - Why is the commit message good or bad? Is it really good or bad?
    - Is it clear enough? Does it provide enough context? Is it too long or too short?

     Output requirements:
     - Work carefully with the line numbers, as they are important for the output.
     - This output will be consumed by another program, so format strictly as described.
     - After your step-by-step thinking, please respond with the following string:
      - The commit messages are good.
      - The commit messages are not good enough. Please improve them. Write commit messages that are clear, concise, and informative.
     - Example output 1:
        Here goes your step by step answer....
        The commit messages are good.
     - Example output 2:
        Here goes your step by step answer....
        The commit messages are not good enough. Please improve them. Write commit messages that are clear, concise, and informative.
""")