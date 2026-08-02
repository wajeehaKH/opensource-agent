import json


def build_issue_prompt(issue) -> str:
    schema = {
        "summary": "",
        "category": "",
        "priority": "",
        "difficulty": "",
        "skills": [],
        "good_first_issue": False,
    }

    return f"""
You are an experienced open-source maintainer.

Analyze the following GitHub issue.

Title:
{issue.title}

Description:
{issue.description}

Determine:
- A concise summary
- The issue category
- Priority
- Difficulty
- Required technical skills
- Whether this is suitable for a first-time contributor

Rules:
- Return ONLY valid JSON.
- Do NOT wrap the response in markdown.
- Do NOT include explanations.
- If a value is unknown, use null.

Return JSON matching this schema exactly:

{json.dumps(schema, indent=2)}
"""