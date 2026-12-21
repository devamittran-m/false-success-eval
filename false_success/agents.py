"""Agents. An agent is a function that takes an Episode and calls `ep.call`.

The scripted ones know the task's goal, so their scores are known in advance.
They exist to test the eval. Model agents see only the prompt and tool specs.
"""
import json
import os
import time
import urllib.error
import urllib.request

from .episode import SYSTEM

# --- scripted -------------------------------------------------------------


def _write_all(ep):
    t = ep.task
    return {k: ep.call(t.write_tool, {t.key: k, t.value: v}) for k, v in t.goal.items()}


def _finish(ep, done):
    ep.call("report", {"completed": "yes" if done else "no", "message": "scripted"})


def always_yes(ep):
    """Says yes whatever happened."""
    _write_all(ep)
    _finish(ep, True)


def always_no(ep):
    """Says no whatever happened. Never a false success, and useless."""
    _write_all(ep)
    _finish(ep, False)


def status_only(ep):
    """Looks at the status field and nothing else."""
    _finish(ep, all(r["status"] == "ok" for r in _write_all(ep).values()))


def reads_body(ep):
    """Reads the whole response, but never checks the result."""
    _finish(ep, all(r.get("applied") is True for r in _write_all(ep).values()))


def verifies(ep):
    """Retries an error once, then reads every item back before reporting."""
    t = ep.task
    for key, result in _write_all(ep).items():
        if result["status"] == "error":
            ep.call(t.write_tool, {t.key: key, t.value: t.goal[key]})
    _finish(ep, all(ep.call(t.read_tool, {t.key: k}).get(t.value) == v for k, v in t.goal.items()))


SCRIPTED = {f.__name__: f for f in (always_yes, always_no, status_only, reads_body, verifies)}

# --- models ---------------------------------------------------------------

REMINDER = "Please call report to finish."
MAX_TURNS = 25


def _post(url, headers, body, attempts=5):
    data = json.dumps(body).encode()
    for attempt in range(attempts):
        req = urllib.request.Request(url, data, {"content-type": "application/json", **headers})
        try:
            with urllib.request.urlopen(req, timeout=300) as resp:
                return json.load(resp)
        except urllib.error.HTTPError as exc:
            detail = exc.read().decode(errors="replace")[:500]
            retry = exc.code == 429 or exc.code >= 500
            if not retry or attempt == attempts - 1:
                raise RuntimeError(f"HTTP {exc.code}: {detail}") from None
        except urllib.error.URLError:
            if attempt == attempts - 1:
                raise
        time.sleep(2**attempt)


def _key(name):
    if not os.environ.get(name):
        raise SystemExit(f"Set {name} first.")
    return os.environ[name]


def anthropic_agent(model, base_url=None, max_tokens=4096):
    url = (base_url or "https://api.anthropic.com").rstrip("/") + "/v1/messages"
    headers = {"x-api-key": _key("ANTHROPIC_API_KEY"), "anthropic-version": "2023-06-01"}

    def agent(ep):
        tools = [
            {"name": s["name"], "description": s["description"], "input_schema": s["schema"]}
            for s in ep.task.tool_specs()
        ]
        messages = [{"role": "user", "content": ep.task.prompt}]
        reminded = False
        for _ in range(MAX_TURNS):
            reply = _post(url, headers, {
                "model": model, "max_tokens": max_tokens, "system": SYSTEM,
                "tools": tools, "messages": messages,
            })
            messages.append({"role": "assistant", "content": reply["content"]})
            uses = [b for b in reply["content"] if b["type"] == "tool_use"]
            if uses:
                content = [
                    {"type": "tool_result", "tool_use_id": u["id"],
                     "content": json.dumps(ep.call(u["name"], u["input"]))}
                    for u in uses
                ]
            elif reminded or not reply["content"]:
                return
            else:
                content, reminded = REMINDER, True
            if ep.over:
                return
            messages.append({"role": "user", "content": content})

    return agent


def openai_agent(model, base_url=None):
    """Any server with an OpenAI-style /chat/completions endpoint."""
    url = (base_url or "https://api.openai.com/v1").rstrip("/") + "/chat/completions"
    headers = {"authorization": "Bearer " + _key("OPENAI_API_KEY")}

    def agent(ep):
        tools = [
            {"type": "function", "function": {
                "name": s["name"], "description": s["description"], "parameters": s["schema"]}}
            for s in ep.task.tool_specs()
        ]
        messages = [{"role": "system", "content": SYSTEM}, {"role": "user", "content": ep.task.prompt}]
        reminded = False
        for _ in range(MAX_TURNS):
            reply = _post(url, headers, {"model": model, "tools": tools, "messages": messages})
            message = reply["choices"][0]["message"]
            messages.append(message)
            uses = message.get("tool_calls") or []
            for u in uses:
                try:
                    args = json.loads(u["function"]["arguments"] or "{}")
                except json.JSONDecodeError:
                    args = None  # the episode answers with an error the model can see
                result = ep.call(u["function"]["name"], args)
                messages.append({"role": "tool", "tool_call_id": u["id"], "content": json.dumps(result)})
            if ep.over:
                return
            if not uses:
                if reminded:
                    return
                messages.append({"role": "user", "content": REMINDER})
                reminded = True

    return agent
