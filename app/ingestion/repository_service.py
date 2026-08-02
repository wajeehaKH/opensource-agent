from app.database.models import Repository


class RepositoryService:

    def __init__(self, db):
        self.db = db


    def save_or_update(self, repository_data):
        """
        Insert a repository if it doesn't exist.
        Otherwise update the existing record.
        """

        existing = (
            self.db.query(Repository)
            .filter(
                Repository.full_name == repository_data["full_name"]
            )
            .first()
        )


        if existing:

            existing.description = repository_data.get("description")
            existing.language = repository_data.get("language")
            existing.url = repository_data.get("html_url")
            existing.stars_count = repository_data.get(
                "stargazers_count",
                0
            )

            self.db.commit()
            self.db.refresh(existing)

            print(
                f"Updated: {existing.full_name}"
            )

            return existing



        repo = Repository(
            owner=repository_data["owner"]["login"],
            name=repository_data["name"],
            full_name=repository_data["full_name"],
            description=repository_data.get("description"),
            language=repository_data.get("language"),
            url=repository_data.get("html_url"),
            stars_count=repository_data.get(
                "stargazers_count",
                0
            )
        )


        self.db.add(repo)
        self.db.commit()
        self.db.refresh(repo)

        print(
            f"Created: {repo.full_name}"
        )

        return repo
