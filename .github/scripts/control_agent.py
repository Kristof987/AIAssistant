import subprocess
import sys

import numpy as np

def main():
    file_path = sys.argv[1]
    code = sys.argv[2]
    agent_type = sys.argv[3]
    json_file_path = sys.argv[4]

    #Ágens megkapja az elérési utat és a kódot
    #A kód minden sora elé beszúr egy szóközt, hogy bekerüljön a diffbe, commitolja (és pusholja ha szükséges)
    #Minden sort sorszámoz
    #Ez az előző 2 lépés 2 küönböző változóba kerül
    #A sorszámozott verzió
    subprocess.run(["python", ".github/scripts/chatgpt_review.py", file_path, code, agent_type, json_file_path])


if __name__ == "__main__":
    main()