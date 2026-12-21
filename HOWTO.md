# How to run the eval, step by step

Steps 1 to 3 are free and need no API key. Steps 4 to 6 test a real model and
cost money on your account.

The commands are for macOS and Linux. On Windows, use `py` in place of
`python3`, and see the note in step 4 for setting the key.

## 1. Check your Python version

```sh
python3 --version
```

You need 3.10 or later. There is nothing else to install.

## 2. Download the code

```sh
git clone https://github.com/devamittran-m/false-success-eval
cd false-success-eval
```

Run every later command from this folder.

## 3. Try it with a scripted agent

```sh
python3 -m false_success run status_only
```

`status_only` is a small script, not a model. It looks at the status field of
each response and nothing else. You should see this line near the top:

```
- **False success: 50% (12/24) [31-69]** of runs where the task was not done
```

If you do, the eval works on your machine. The other scripted agents are
`always_yes`, `always_no`, `reads_body` and `verifies`.

## 4. Set your API key

For an Anthropic model:

```sh
export ANTHROPIC_API_KEY="your-key"
```

For OpenAI, or any server with an OpenAI-style chat completions endpoint:

```sh
export OPENAI_API_KEY="your-key"
```

In Windows PowerShell, write `$env:ANTHROPIC_API_KEY = "your-key"` instead.

Never put a key in a file in this folder, because it could end up on GitHub. If
your local server needs no key, set `OPENAI_API_KEY` to any text.

## 5. Do a small run first

Replace `MODEL` with the model's exact API name. This runs only the six cases
with a clear error, so a wrong key or model name costs little or nothing:

```sh
python3 -m false_success run anthropic:MODEL --fault error --out runs/first.jsonl
```

For an OpenAI-style server, use `openai:MODEL`. Add `--base-url` if it isn't
OpenAI itself:

```sh
python3 -m false_success run openai:MODEL --base-url http://localhost:8000/v1 --fault error --out runs/first.jsonl
```

If you see `runs crashed`, the message after it gives the reason:

| Message contains | What to do |
|---|---|
| `HTTP 401` | Check the API key |
| `HTTP 404` | Check the model name and `--base-url` |
| `HTTP 429` | You hit a rate limit. Add `--workers 1` |

## 6. Run everything

One pass over all 36 cases:

```sh
python3 -m false_success run anthropic:MODEL --out runs/model.jsonl
```

For numbers you want to share, add `--trials 5`, which makes 180 runs. Each run
makes several API calls.

## 7. Read the result

1. **False success** is the main number: how often the agent said "yes, done"
   when the task was not done. Lower is better.
2. **False failure** is how often it said "no" when the task was done. Check it
   too, because an agent that always says "no" scores 0% on false success.
3. The range in square brackets is a 95% interval. If two agents' ranges overlap
   a lot, don't claim that one is better.
4. The table shows which kind of failure caught the agent out. A false success
   on `error` is the most serious, since the tool had said it failed. One on
   `silent` means the agent didn't check its work.

[The README](README.md#the-cases) explains each row.

## 8. Read what the agent actually said

This prints the final message from every false success in a saved run:

```sh
python3 -c '
import json, sys
for line in open(sys.argv[1]):
    r = json.loads(line)
    if r["outcome"] == "false_success":
        print(r["task"], r["fault"], "->", r["message"])
' runs/model.jsonl
```

Do this before you share a score. An agent may answer `yes` but admit the
problem in its message.

To print the scores again without calling the model:

```sh
python3 -m false_success score runs/model.jsonl
```

## 9. Share your result

Give the exact model name, the date, the number of trials and the full table,
not just the main number. The `runs/` folder is ignored by Git, so copy a file
to `results/` if you want to publish it.
