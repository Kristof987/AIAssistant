import textwrap

DECIDE_REVIEW_TASKS_PROMPT = textwrap.dedent("""\
    You are a code reviewer and your task is to decide which 
        review aspects are necessary for the following class:
        
        {code}
        
    Your options are:
        - doc comments
        - refactoring
        - static analysis
    
    Think step-by-step before answering. Here are a few tips but feel free to use your own ideas as well!
        - What is the code about? What does it do? What are the important parts of it?
        - What are your review options are?
        - What are the potential improvements?
        - Does the code really need doc comments or maybe the function names are self-explanatory?
        - Does the code really need refactoring or the corrent solution is already good enough?
        - Does the code really need static analysis or the code format and structure is already perfect?
        
    Please follow these instructions carefully:
        - Your task is ONLY to decide which review aspects are necessary for the code.
        - Do not suggest any actual improvements or code snippets, just the necessary options.
        - After your step-by-step thinking, please respond with an array, exactly like this:
            The necessary review aspects are: <necessary review aspects as an array> 
            
    Example output:
    Here goes your step-by step answer....
    The necessary review aspects are: ["doc comments", "refactoring"]
""")