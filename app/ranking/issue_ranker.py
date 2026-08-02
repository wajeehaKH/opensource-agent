class IssueRanker:

    def score(self, issue):

        score = 0

        labels = (issue.labels or "").lower()

        if not issue.has_assignee:
            score += 20

        if "good first issue" in labels:
            score += 50

        if "help wanted" in labels:
            score += 30

        if "documentation" in labels:
            score += 15

        if "bug" in labels:
            score += 25

        if issue.description:

            if len(issue.description) < 1000:
                score += 10
            else:
                score -= 5

        return score
