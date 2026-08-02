from app.ingestion.sync import GitHubSyncService

service = GitHubSyncService()

try:
    service.sync_repository(
        owner="fastapi",
        repo="fastapi",
    )
finally:
    service.close()
