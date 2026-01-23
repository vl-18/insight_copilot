from schemas.problem_schema import ProblemUnderstanding
from utils.llm import call_llm
from pathlib import Path
import json


class ProblemUnderstandingAgent:

    def __init__(self):
        self.prompt_template = Path(
            "prompts/problem_understanding.md"
        ).read_text()

    def run(self, problem_statement: str | None) -> ProblemUnderstanding:
        filled_prompt = self.prompt_template.replace(
            "{{ problem_statement }}",
            problem_statement or "No explicit problem given."
        ).replace(
            "{{ schema }}",
            ProblemUnderstanding.schema_json()
        )

        response = call_llm(filled_prompt)

        # DEBUG LOG 
        print("\n[ProblemUnderstandingAgent] RAW LLM RESPONSE:")
        print(response)

        parsed = json.loads(response)

        return ProblemUnderstanding(**parsed)
