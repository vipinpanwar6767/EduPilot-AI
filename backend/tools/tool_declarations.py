import json


BUDGET_CALCULATOR_TOOL = {
    "type": "function",

    "name": "calculate_remaining_budget",

    "description": (
        "Calculate the remaining budget after paying "
        "a course fee and determine whether the "
        "student can afford the course. "
        "Use only when both amounts are known."
    ),

    "parameters": {
        "type": "object",

        "properties": {

            "budget": {
                "type": "integer",
                "description": (
                    "The student's total available "
                    "budget in INR."
                )
            },

            "course_fee": {
                "type": "integer",
                "description": (
                    "The total course fee in INR."
                )
            }
        },

        "required": ["budget", "course_fee"]
    }
}

KNOWLEDGE_SEARCH_TOOL = {
    "type": "function",

    "name": "search_knowledge_base",

    "description": (
        "Search the EduPilot course catalogue for "
        "course fees, duration, eligibility, syllabus, "
        "course recommendations and other course details. "
        "Use this tool whenever the user asks about "
        "information from the course catalogue."
    ),

    "parameters": {
        "type": "object",

        "properties": {
            "query": {
                "type": "string",
                "description": (
                    "The student's question about "
                    "courses or educational information."
                )
            }
        },

        "required": ["query"]
    }
}

if __name__ == "__main__":

    print(json.dumps(BUDGET_CALCULATOR_TOOL, indent=4))