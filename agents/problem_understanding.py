from schemas.problem_schema import ProblemUnderstanding
from utils.llm import call_llm
from pathlib import Path
import json
#from utils.json_utils import extract_last_json
from utils.json_utils import extract_data_json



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

        # parsed = json.loads(response)
        # parsed = extract_last_json(response)

        parsed = extract_data_json(
    response,
    required_keys=[
        "has_problem",
        "problem_type",
        "key_metrics",
        "time_focus",
        "segments_of_interest",
        "analysis_goals",
        "success_definition",
        "assumptions",
    ],
)
        return ProblemUnderstanding(**parsed)
