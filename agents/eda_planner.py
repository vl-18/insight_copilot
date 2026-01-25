from schemas.eda_plan_schema import EDAPlan
from utils.llm import call_llm
from pathlib import Path
import json
from utils.json_utils import extract_data_json




class EDAPlanningAgent:

    def __init__(self):
        self.prompt_template = Path(
            "prompts/eda_planner.md"
        ).read_text()

    def run(self, problem_understanding, dataset_schema: dict) -> EDAPlan:
        filled_prompt = (
            self.prompt_template
            .replace("{{ problem_understanding }}", str(problem_understanding))
            .replace("{{ dataset_schema }}", str(dataset_schema))
            .replace("{{ schema }}", EDAPlan.schema_json())
        )

        response = call_llm(filled_prompt)

        print("\n[EDAPlanningAgent] RAW LLM RESPONSE:")
        print(response)

        parsed = json.loads(response)
        # parsed = extract_last_json(response)

        # parsed = extract_data_json(
        #     response,
        #     required_keys=[
        #         "analysis_type",
        #         "recommended_analyses",
        #         "charts",
        #         "group_bys",
        #         "filters",
        #         "priority",
        #         "assumptions",
        #     ],
        # )
        return EDAPlan(**parsed)
