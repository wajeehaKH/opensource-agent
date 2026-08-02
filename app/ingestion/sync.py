from datetime import datetime

from app.github.client import GitHubClient
from app.database.models import Repository

from app.ingestion.repository_service import RepositoryService
from app.ingestion.issue_service import IssueService
from app.ingestion.sync_run_service import SyncRunService

from app.database.connection import SessionLocal



class GitHubSyncService:

    def __init__(self):

        self.db = SessionLocal()

        self.github = GitHubClient()

        self.repository_service = RepositoryService(
            self.db
        )

        self.issue_service = IssueService(
            self.db
        )

        self.sync_run_service = SyncRunService(
            self.db
        )



    def sync_repository(
        self,
        owner,
        repo
    ):

        print(f"Syncing {owner}/{repo}...")

        sync_run = None

        try:

            # -------------------------
            # Fetch repository from GitHub
            # -------------------------

            repository_data = (
                self.github
                .get_repository(
                    owner,
                    repo
                )
            )

            print("API RESPONSE:")
            print(repository_data["name"])
            print(repository_data["full_name"])


            # -------------------------
            # Save repository
            # -------------------------

            repository = (
                self.repository_service
                .save_or_update(
                    repository_data
                )
            )

            print(
                f"Updated: {repository.full_name}"
            )


            # -------------------------
            # Create sync run record
            # -------------------------

            sync_run = (
                self.sync_run_service
                .start(
                    repository.id
                )
            )


            # -------------------------
            # Fetch issues
            # -------------------------

            issues = (
                self.github
                .get_open_issues(
                    owner,
                    repo
                )
            )

            print(
                f"Fetched {len(issues)} open issues"
            )


            # -------------------------
            # Save issues
            # -------------------------

            for issue in issues:

                # Ignore pull requests
                if "pull_request" in issue:
                    continue

                self.issue_service.save_or_update(
                    issue,
                    repository.id
                )


            # -------------------------
            # Complete sync
            # -------------------------

            self.sync_run_service.complete_success(
                sync_run
            )

            print(
                "Repository sync completed."
            )


        except Exception as e:

            self.db.rollback()

            if sync_run:
                self.sync_run_service.complete_failure(
                    sync_run,
                    e
                )

            raise




    def sync_all(
        self,
        repositories
    ):

        for repository in repositories:

            self.sync_repository(
                owner=repository.owner,
                repo=repository.name
            )



    def close(self):

        self.db.close()
