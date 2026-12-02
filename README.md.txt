# Task 02 – Structured Output
## AI Study Task Organizer

### Objective
Create a small Python program that asks a model for JSON, validates the response against a schema, rejects bad output, and retries with a repair instruction.

### Files
- `main.py` – JSON parsing, validation, and retry logic.
- `schema.json` – formal JSON Schema for the expected output.
- `sample_output.txt` – output from the test run.

### Requirements
Python 3.9 or later. No extra packages are needed for the demo.

### Run the project
Open a terminal in this folder and run:
`python main.py`

### How it works
The program asks for a study task to be organized into four fields: task_title, category, priority, and steps. It checks the JSON structure, field types, allowed category and priority values, and the number and contents of the steps.

The demo intentionally returns an invalid category on its first attempt. The validator rejects it. The retry path sends the reason for failure back in a repair prompt. The second response is valid and is printed as formatted JSON.

### Real model connection
The demo uses sample model replies so it runs without an API key. To connect a real AI model, replace `demo_model_call()` in `main.py` with your chosen model provider's call. It must accept a prompt string and return the model's response text. Keep the validation and retry functions so untrusted model output is checked before use.

### Work note
I chose a study-task organizer because it has a small set of clear fields. I wrote the schema first, then added checks for required keys, data types, allowed values, and list length. I tested the retry path using an invalid first response and a valid second response. The most important decision was to validate the model's output in Python instead of assuming the model always follows instructions.
