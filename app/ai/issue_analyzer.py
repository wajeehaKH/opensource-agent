import logging

from app.ai.llm import OllamaClient
from app.ai.parser import parse_json
from app.ai.prompt_builder import build_issue_prompt
from app.schemas.issue_analysis import IssueAnalysis

logger = logging.getLogger(__name__)

class IssueAnalyzer:
    def __init__(self):
        self.llm = OllamaClient()

    def analyze(self, issue) -> dict:

        logger.info(
            "Starting AI analysis for issue %s",
            issue.id,
        )

        prompt = build_issue_prompt(issue)

        response = self.llm.generate(prompt)
        logger.info(
            "Completed AI analysis for issue %s",
            issue.id,
        )

        print("RAW LLM RESPONSE:")
        print(response)

        analysis = parse_json(response)

        print("PARSED JSON:")
        print(analysis)

        return IssueAnalysis.model_validate(
            analysis
        )