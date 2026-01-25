import json
import re

def extract_last_json(text: str) -> dict:
    """
    Extracts the last JSON object from an LLM response.
    Handles markdown ```json blocks and extra text safely.
    """
    # Remove markdown code fences
    cleaned = re.sub(r"```json|```", "", text)

    # Find all JSON objects
    matches = re.findall(r"\{[\s\S]*?\}", cleaned)

    if not matches:
        raise ValueError("No JSON object found in LLM response")

    # Parse the LAST JSON block (the actual answer)
    return json.loads(matches[-1])

def extract_data_json(text: str, required_keys: list[str]) -> dict:
    """
    Extracts the JSON object that contains all required_keys.
    Ignores schema-like JSON blocks.
    """
    # Remove markdown code fences
    cleaned = re.sub(r"```json|```", "", text)

    # Find all candidate JSON objects
    candidates = re.findall(r"\{[\s\S]*?\}", cleaned)

    if not candidates:
        raise ValueError("No JSON objects found in LLM response")

    for candidate in candidates:
        try:
            obj = json.loads(candidate)
        except Exception:
            continue

        # Check if this looks like DATA, not schema
        if all(key in obj for key in required_keys):
            return obj

    raise ValueError("No valid data JSON found (only schema detected)")