# app/ingestion/issue_service.py

from app.database.models import Issue
from datetime import datetime, timezone


class IssueService:

    def __init__(self, db):
        self.db = db


    def save_or_update(self, issue_data, repository_id):

        existing = (
            self.db.query(Issue)
            .filter(
                Issue.github_issue_id == issue_data["id"]
            )
            .first()
        )


        if existing:

            existing.title = issue_data.get("title")
            existing.description = issue_data.get("body")
            existing.issue_url = issue_data.get("html_url")
            existing.state = issue_data.get("state")

            labels = issue_data.get("labels", [])

            existing.labels = ",".join(
                [
                    label["name"]
                    for label in labels
                ]
            )

            existing.has_assignee = (
                issue_data.get("assignee") is not None
            )


            self.db.commit()

            print(
                f"Updated issue: #{existing.github_issue_id}"
            )

            return existing



        labels = issue_data.get("labels", [])

        label_names = ",".join(
            [
                label["name"]
                for label in labels
            ]
        )


        issue = Issue(

            github_issue_id=issue_data["id"],

            repository_id=repository_id,

            title=issue_data.get("title"),

            description=issue_data.get("body"),

            issue_url=issue_data.get("html_url"),

            state=issue_data.get("state"),

            labels=label_names,

            has_assignee=(
                issue_data.get("assignee") is not None
            )

        )


        self.db.add(issue)

        self.db.commit()

        self.db.refresh(issue)


        print(
            f"Created issue: #{issue.github_issue_id}"
        )


        return issue



    def search(
        self,
        query=None,
        sort="created_at"
    ):

        result = (
            self.db
            .query(Issue)
        )


        if query:

            result = result.filter(
                Issue.title.ilike(
                    f"%{query}%"
                )
            )


        if sort == "title":

            result = result.order_by(
                Issue.title.asc()
            )


        elif sort == "updated_at":

            result = result.order_by(
                Issue.updated_at.desc()
            )


        else:

            result = result.order_by(
                Issue.created_at.desc()
            )


        return result.all()



    def ranked(
        self,
        limit=10
    ):

        issues = (
            self.db
            .query(Issue)
            .all()
        )


        scored = []


        for issue in issues:

            score = 0


            # Title importance
            title = (
                issue.title or ""
            ).lower()


            keywords = [
                "bug",
                "fix",
                "error",
                "crash",
                "broken",
                "security"
            ]


            for word in keywords:
                if word in title:
                    score += 5



            # Label importance
            labels = (
                issue.labels or ""
            ).lower()


            if "bug" in labels:
                score += 10


            if "security" in labels:
                score += 15


            if "enhancement" in labels:
                score += 3



            # Freshness score
            if issue.created_at:

                days_old = (
                    datetime.now(timezone.utc)
                    -
                    issue.created_at.replace(
                        tzinfo=timezone.utc
                    )
                ).days


                freshness = max(
                    0,
                    30 - days_old
                )

                score += freshness



            scored.append(
                (
                    score,
                    issue
                )
            )


        scored.sort(
            key=lambda x: x[0],
            reverse=True
        )


        return [
            issue
            for score, issue in scored[:limit]
        ]

