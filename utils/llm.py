# def call_llm(prompt: str) -> str:
#     """
#     call_llm stub test for problem understanding agent
    
#     """

#     if "ProblemUnderstanding" in prompt:  
#         return """{
#             "has_problem": true,
#             "problem_type": "business",
#             "key_metrics": ["sales", "revenue"],
#             "time_focus": "trend",
#             "segments_of_interest": ["region"],
#             "analysis_goals": [
#                 "identify causes of declining sales",
#                 "compare north region with others"
#             ],
#             "success_definition": "Sales stabilize or grow in north region",
#             "assumptions": [
#                 "Data contains regional sales",
#                 "Time series data is available"
#             ]
#         }"""

# def call_llm(prompt: str) -> str:
#     """
#     call_llm stub test for EDA Planner agent

#     """
#     if "EDAPlan" in prompt:
#         return """{
#             "analysis_type": "diagnostic",
#             "recommended_analyses": [
#                 "trend_analysis",
#                 "regional_comparison"
#             ],
#             "charts": [
#                 {
#                     "type": "line",
#                     "x": "date",
#                     "y": "sales",
#                     "group_by": "region",
#                     "purpose": "Detect declining trends by region"
#                 }
#             ],
#             "group_bys": ["region"],
#             "filters": [],
#             "priority": "high",
#             "assumptions": [
#                 "date column exists",
#                 "sales is numeric"
#             ]
#         }"""



def call_llm(prompt: str) -> str:

    if "ProblemUnderstanding" in prompt:
        return """{
            "has_problem": true,
            "problem_type": "business",
            "key_metrics": ["sales", "revenue"],
            "time_focus": "trend",
            "segments_of_interest": ["region"],
            "analysis_goals": [
                "identify causes of declining sales",
                "compare north region with others"
            ],
            "success_definition": "Sales stabilize or grow in north region",
            "assumptions": [
                "Data contains regional sales",
                "Time series data is available"
            ]
        }"""

    if "EDAPlan" in prompt:
        return """{
            "analysis_type": "diagnostic",
            "recommended_analyses": [
                "trend_analysis",
                "regional_comparison"
            ],
            "charts": [
                {
                    "type": "line",
                    "x": "date",
                    "y": "sales",
                    "group_by": "region",
                    "purpose": "Detect declining trends by region"
                }
            ],
            "group_bys": ["region"],
            "filters": [],
            "priority": "high",
            "assumptions": [
                "date column exists",
                "sales is numeric"
            ]
        }"""

    return "{}"
