"""
Task 02 - Structured Output: AI Study Task Organizer
Runs with sample replies and no API key. Replace demo_model_call()
with your chosen AI provider's call to connect a real model.
"""
import json
from typing import Any, Callable

SCHEMA_DESCRIPTION = """
Return only a JSON object with exactly these keys:
task_title: non-empty string
category: one of Programming, Mathematics, Other
priority: one of Low, Medium, High
steps: list of 1 to 5 non-empty strings
Do not add Markdown or extra text.
"""

def validate_task(data: Any) -> tuple[bool, str]:
    if not isinstance(data, dict):
        return False, "Response must be a JSON object."
    required = {"task_title", "category", "priority", "steps"}
    if set(data) != required:
        return False, "Missing or extra keys. Required: task_title, category, priority, steps."
    if not isinstance(data["task_title"], str) or not data["task_title"].strip():
        return False, "task_title must be a non-empty string."
    if data["category"] not in {"Programming", "Mathematics", "Other"}:
        return False, "category must be Programming, Mathematics, or Other."
    if data["priority"] not in {"Low", "Medium", "High"}:
        return False, "priority must be Low, Medium, or High."
    steps = data["steps"]
    if not isinstance(steps, list) or not 1 <= len(steps) <= 5:
        return False, "steps must contain 1 to 5 items."
    if not all(isinstance(x, str) and x.strip() for x in steps):
        return False, "Every step must be a non-empty string."
    return True, "Valid output."

def build_prompt(task: str) -> str:
    return SCHEMA_DESCRIPTION + "\nStudent task: " + task

def get_valid_task(task: str, model_call: Callable[[str], str], max_attempts: int = 2) -> dict:
    prompt = build_prompt(task)
    last_error = "No response received."
    for attempt in range(1, max_attempts + 1):
        raw = model_call(prompt)
        try:
            parsed = json.loads(raw)
            valid, reason = validate_task(parsed)
            if valid:
                print(f"Attempt {attempt}: valid output received.")
                return parsed
            last_error = reason
        except json.JSONDecodeError as exc:
            last_error = f"Invalid JSON: {exc.msg}"
        print(f"Attempt {attempt}: rejected - {last_error}")
        prompt = (
            "Your previous response was rejected. Reason: " + last_error +
            "\nReturn corrected JSON only.\n" + SCHEMA_DESCRIPTION +
            "\nStudent task: " + task
        )
    raise ValueError(f"Failed after {max_attempts} attempts. Last error: {last_error}")

# Demo: first response is invalid (category is not an allowed value);
# second response is valid. Replace this with a real model API call if needed.
def demo_model_call(prompt: str) -> str:
    if "previous response was rejected" not in prompt:
        return json.dumps({
            "task_title": "Learn Python loops",
            "category": "Coding",
            "priority": "High",
            "steps": ["Read about loops"]
        })
    return json.dumps({
        "task_title": "Learn Python loops",
        "category": "Programming",
        "priority": "High",
        "steps": [
            "Read what a for loop does",
            "Study a simple Python example",
            "Write and run a small loop"
        ]
    })

if __name__ == "__main__":
    task = "I need to learn Python loops for my programming class."
    try:
        result = get_valid_task(task, demo_model_call)
        print("\nFinal validated JSON:")
        print(json.dumps(result, indent=4))
    except ValueError as exc:
        print("Task failed:", exc)
