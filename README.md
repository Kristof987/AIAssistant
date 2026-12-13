<div align="center">

# AIAssistant

**A multi-agent AI code reviewer that runs on every pull request and leaves comments on the exact lines that need attention.**

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?logo=githubactions&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI_GPT--4o--mini-412991?logo=openai&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?logo=langchain&logoColor=white)
![Ruff](https://img.shields.io/badge/Ruff-D7FF64?logo=ruff&logoColor=black)

</div>

---

## What it does

When a pull request is opened or updated, a GitHub Actions workflow:

1. collects the files changed in the pull request (or, for a new push, in the latest commit),
2. skips the files listed in `.llmignore`,
3. asks a **router agent** which kinds of review each file actually needs,
4. runs only those **specialist agents** on the file,
5. posts their suggestions as **inline review comments** on the relevant lines,
6. and reviews the **commit messages** of the pull request.

The goal is not to comment on everything, but to say only what a careful human reviewer would say.

---

## How it works

```mermaid
flowchart LR
    PR["Pull request<br/>opened / updated"] --> CF["Changed files"]
    CF --> IG{".llmignore"}
    IG -- "reviewed" --> R["Router agent<br/>which reviews are needed?"]
    R --> D["Documentation"]
    R --> F["Refactoring"]
    R --> S["Static analysis<br/>(beyond Ruff)"]
    R --> O["Performance"]
    R --> X["Security"]
    D & F & S & O & X --> J["JSON suggestions<br/>{line, comment}"]
    J --> GH["Inline comments<br/>on the pull request"]
    PR --> CM["Commit message<br/>reviewer"] --> GH
```

### The agents

| Agent | Looks for |
|---|---|
| **Router** | Decides per file which of the five reviews are worth running, so a simple, readable file is not flooded with comments. |
| **Documentation** | Missing or unclear doc comments, but not on self-explanatory functions. |
| **Refactoring** | Structural improvements that keep the behaviour unchanged. |
| **Static analysis** | Problems a linter cannot fix automatically; anything Ruff already handles is left to Ruff. |
| **Performance** | Real inefficiencies, not micro-optimisations. |
| **Security** | Vulnerabilities and risky patterns. |
| **Commit messages** | Whether the commit messages are clear, informative and consistent. |

### Design decisions

- **Routing before reviewing.** One cheap call decides which specialists run. This saves tokens and cuts the noise that makes AI reviews easy to ignore.
- **Line-numbered input, structured output.** The code is sent with line numbers, and every agent must answer with a JSON array of `{ "line", "comment" }` objects, which a script turns into review comments anchored to those lines.
- **Telling the model when *not* to comment.** Each prompt includes examples of code that is already fine (a self-explanatory name, a loop that is slightly longer but clear) and asks for step-by-step reasoning before the final answer.
- **Working with existing tools.** Ruff runs in the same pipeline, and the static analysis agent is told to skip what Ruff can fix, so the two do not duplicate each other.
- **`.llmignore`.** Like `.gitignore`, it keeps generated files, migrations and configuration out of the review (and out of the token bill).

---

## Tech stack

Python · GitHub Actions · OpenAI GPT-4o-mini via LangChain · PyGithub (review comments) · Ruff

---

## Try it on your repository

1. Copy `.github/`, `common/`, `consts/` and `.llmignore/` into your repository.
2. Add your OpenAI key as a repository secret named **`OPENAI_API_KEY`** (*Settings → Secrets and variables → Actions*).
3. Make sure workflows may comment on pull requests: the workflow requests `pull-requests: write`.
4. List anything that should not be reviewed in `.llmignore/llmignore_files.txt`.
5. Open a pull request: the review comments appear within a few minutes.

The repository includes a small **Django to-do app** (`todo_project/`), which served as the test target during development.

---

## Repository layout

```
.github/
  workflows/chatgpt_code_review.yml   the pipeline that runs on every pull request
  scripts/control_agent.py            router and specialist agents
  scripts/pr_inline_comment.py        posts the suggestions as inline review comments
  scripts/get_pr_comments.py          reads the pull request's commit messages
consts/                               one prompt per agent
common/llm_functions.py               shared LLM call
.llmignore/                           files excluded from the review
todo_project/                         Django app used as the review target
```

---

## Known limitations and next steps

An LLM reviewer needs guard rails; these are the next ones to add:

- **Line numbers can drift.** Numbering the lines helps, but a comment can still land one or two lines off. Validating each suggested line against the diff would catch this.
- **Free-text answers are fragile to parse.** The agents end with a sentence followed by JSON, which the script extracts with regular expressions. Native structured output (JSON schema) would make this robust.
- **Fewer, better comments matter more than coverage.** The router and the "when the code is fine" examples are there to cut nitpicking; the next step is to measure how many comments are useful on more repositories.
- **Each file should be reviewed independently.** Agents should not share conversation memory between files, so one file's context does not influence another's review.

---

<div align="center">

Built by **Kristóf Koleszár** · BME, Computer Science Engineering

</div>
