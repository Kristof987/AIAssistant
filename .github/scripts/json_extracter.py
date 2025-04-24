import re
import json
import sys

output = sys.argv[1]

match = re.search(r"```json\s*(\{.*?\})\s*```", output, re.DOTALL)
if match:
    json_str = match.group(1)
    data = json.loads(json_str)
    print(data)
else:
    print(output)