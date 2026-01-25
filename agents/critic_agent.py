from schemas.critic_schema import CriticOutput
from utils.llm import call_llm
from pathlib import Path
import json
from utils.json_utils import extract_last_json

class CriticAgent:

    def __init__(self):
        self.prompt_template = Path(
            "prompts/critic_agent.md"
        ).read_text()

    def run(self, problem_understanding, eda_plan, insights) -> CriticOutput:
        filled_prompt = (
            self.prompt_template
            .replace("{{ problem_understanding }}", str(problem_understanding))
            .replace("{{ eda_plan }}", str(eda_plan))
            .replace("{{ insights }}", str(insights))
            .replace("{{ schema }}", CriticOutput.schema_json())
        )

        response = call_llm(filled_prompt)

        print("\n[CriticAgent] RAW LLM RESPONSE:")
        print(response)

        parsed = json.loads(response)
        # parsed = extract_last_json(response)
        return CriticOutput(**parsed)
