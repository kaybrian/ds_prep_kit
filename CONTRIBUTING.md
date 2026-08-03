# Contributing

Prep Kit is open source under the MIT license, and problems are the heart of
it. New problems, new tracks, clearer statements and bug fixes are all
welcome.

## Getting set up

```bash
git clone <your fork>
cd ds_prep_kit
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python run_tests.py solutions   # every reference answer should pass
.venv/bin/streamlit run app.py            # the web app
```

## Where things live

| Path | What it holds |
| --- | --- |
| `app.py` | Streamlit web app: login, track choice, editor, grading UI |
| `run_tests.py` | Terminal grader entry point |
| `src/` | Application code: engine, grader, auth, database, tracks |
| `src/stories/` | Story style problem statements shown in the web app |
| `problems/` | `starter_*.py` (learners edit these) and `solutions_*.py` |
| `sql/` | Two SQL sandboxes with their own runners, schemas and prompts |
| `data/` | Created at runtime; holds the SQLite database (never committed) |

## Adding a Python problem

1. Add a stub with a clear docstring to the right `problems/starter_<domain>.py`.
   The docstring is the fallback problem statement, so spell out the return
   type, an example, and the edge cases.
2. Add the reference implementation with the same name to
   `problems/solutions_<domain>.py`.
3. Register test cases in `TESTS` in `src/grader.py`. Each entry is the
   function name plus a lambda that builds fresh arguments. Add at least one
   edge case. If the result is stochastic, add a tolerance in `LOOSE`.
4. Optional but appreciated: a story statement in `src/stories/`, keyed by
   `(domain, function_name)`.
5. Run `python run_tests.py solutions` and make sure everything passes.

## Adding a SQL problem

1. Pick a sandbox: `sql/sql_runner.py` (general) or `sql/banking_runner.py`.
2. Add the prompt to `PROMPTS`, the reference query to `SOLUTIONS` (with the
   order sensitivity flag), and the id to `QIDS`.
3. Add an empty entry to `sql/my_queries.py` or `sql/banking_queries.py`.
4. Describe it in `sql/problems.md` if it belongs to the general set, or add
   a story statement in `src/stories/sql.py`.
5. Run `python sql_runner.py selftest` from the `sql/` folder.

## Adding a career track

Tracks are plain data in `src/tracks.py`. Add a dict with an id, a label, a
one line blurb and the list of section ids it covers. Section ids come from
`DOMAINS` and `SQL_SETS` in `src/engine.py`.

## Style

- Plain, direct language in statements and comments. Write for someone
  reading the problem for the first time.
- No em dashes in code, comments or docs. Use commas, colons or a new
  sentence.
- Keep files under 500 lines. If a module grows past that, split it.
- Solutions favor clarity over cleverness; they are teaching material.

## Pull requests

Keep them focused: one problem set, one fix or one feature per PR. Say what
you changed and why in a couple of sentences, and make sure
`python run_tests.py solutions` passes before you open it.
