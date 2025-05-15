import textwrap

DECIDE_REVIEW_TASKS_PROMPT = textwrap.dedent("""\
    You are a code reviewer and your task is to decide which 
        review aspects are necessary for the following class:
        
        {code}
        
    Your options are:
        - doc comments
        - refactor
        - static analysis
        - optimality
        - security
    
    Think step-by-step before answering. Here are a few tips but feel free to use your own ideas as well!
        - What is the code about? What does it do? What are the important parts of it?
        - What are your review options are?
        - What are the potential improvements?
    
    Here are some cases when the code is correct:
        - A function name is self-explanatory -> Doc comment is not necessary (Example: "def get_user_name()")
        - The current solution is already good enough -> It can be done in a better way but it is not necessary (Example:
            numbers = [1, 2, 3, 4, 5]
            squares = []
            for num in numbers:
                squares.append(num * num)) -> It can be done in two lines instead of four but it is not necessary
        - The code is already fine regarding static analysis -> Only line length or missing exceptions are the problem (At most cases it's not crucial)
        
    Please follow these instructions carefully:
        - Your task is ONLY to decide which review aspects are necessary for the code.
        - Only return the review aspects that are necessary. Some of them may not be necessary.
        - Do not suggest any actual improvements or code snippets, just the necessary options.
        - After your step-by-step thinking, please respond with an array, exactly like this:
            The necessary review aspects are: <necessary review aspects as an array> 
            
    Example output:
    Here goes your step-by step answer....
    The necessary review aspects are: ["doc comments", "refactoring"]
""")