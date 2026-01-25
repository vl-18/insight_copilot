# ##Stub test llm

# def call_llm(prompt: str) -> str:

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
    
#     if "InsightSet" in prompt:
#         return """{
#             "insights": [
#                 {
#                     "title": "North region sales declined sharply",
#                     "finding": "Sales in the North region declined by approximately 18% over the last 3 quarters",
#                     "evidence": "Trend analysis shows consistent decline in line chart",
#                     "why_it_matters": "North region contributes a significant portion of overall revenue",
#                     "suggested_action": "Investigate pricing, supply, and competition in the North region",
#                     "impact": "high",
#                     "confidence": 0.85
#                 },
#                 {
#                     "title": "Sales decline is isolated to one region",
#                     "finding": "Other regions show stable or growing sales",
#                     "evidence": "Regional comparison shows flat or upward trends elsewhere",
#                     "why_it_matters": "This suggests a region-specific issue rather than company-wide decline",
#                     "suggested_action": "Conduct region-specific diagnostics instead of global changes",
#                     "impact": "medium",
#                     "confidence": 0.78
#                 }
#             ]
#         }"""
    
#     if "CriticOutput" in prompt:
#         return """{
#             "validated_insights": [
#                 {
#                     "title": "North region sales declined sharply",
#                     "final_decision": "accept",
#                     "reasoning": "Insight is supported by trend analysis and is highly actionable",
#                     "impact_score": 0.92,
#                     "confidence_adjusted": 0.88
#                 },
#                 {
#                     "title": "Sales decline is isolated to one region",
#                     "final_decision": "accept",
#                     "reasoning": "Regional comparison strongly supports this insight",
#                     "impact_score": 0.81,
#                     "confidence_adjusted": 0.80
#                 }
#             ],
#             "rejected_insights": [],
#             "assumptions_and_limitations": [
#                 "Causality is inferred, not proven",
#                 "External market factors are not included"
#             ]
#         }"""

#     return "{}"


import os
from groq import Groq
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv() 

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
MODEL_NAME = "llama-3.1-8b-instant"


def call_llm(prompt: str) -> str:
    response = client.chat.completions.create(
        #model="llama3-70b-8192",
        #model="llama-3.1-70b-versatile",
        model= MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": "You are a precise analytical assistant. Always return response ONLY in valid JSON."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2,
        max_tokens=1024
    )

    return response.choices[0].message.content
