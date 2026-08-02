import requests

from .config import GITHUB_TOKEN

class GitHubClient:

    BASE_URL = "https://api.github.com"

    def __init__(self):
        
        self.headers = {
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {GITHUB_TOKEN}"
        }

    def get_repository(self, owner, repo):

        url = f"{self.BASE_URL}/repos/{owner}/{repo}"
        print("REQUEST URL:", url)

        response = requests.get(
            url,
            headers=self.headers
        )

        response.raise_for_status()
        data = response.json()

        print("API RESPONSE:")
        # print(data)

        return data

    def get_open_issues(self, owner, repo):

        issues = []

        page = 1

        while True:

            url = f"{self.BASE_URL}/repos/{owner}/{repo}/issues"

            params = {
                "state": "open",
                "per_page": 100,
                "page": page
            }


            response = requests.get(
                url,
                headers=self.headers,
                params=params
            )


            response.raise_for_status()


            items = response.json()


            if not items:
                break


            # Remove pull requests
            page_issues = [
                item
                for item in items
                if "pull_request" not in item
            ]


            issues.extend(page_issues)


            page += 1


        return issues


