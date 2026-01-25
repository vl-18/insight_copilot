from schemas.insight_schema import InsightSet
from utils.llm import call_llm
from pathlib import Path
import json
from utils.json_utils import extract_last_json

class InsightGenerationAgent:

    def __init__(self):
        self.prompt_template = Path(
            "prompts/insight_generator.md"
        ).read_text()

    def run(self, problem_understanding, eda_plan, dataset_summary: dict) -> InsightSet:
        filled_prompt = (
            self.prompt_template
            .replace("{{ problem_understanding }}", str(problem_understanding))
            .replace("{{ eda_plan }}", str(eda_plan))
            .replace("{{ dataset_summary }}", str(dataset_summary))
            .replace("{{ schema }}", InsightSet.schema_json())
        )

        response = call_llm(filled_prompt)

        print("\n[InsightGenerationAgent] RAW LLM RESPONSE:")
        print(response)

        parsed = json.loads(response)
        #parsed = extract_last_json(response)
        return InsightSet(**parsed)
