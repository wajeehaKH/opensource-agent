from datetime import datetime

from app.database.models import SyncRun


class SyncRunService:

    def __init__(self, db):
        self.db = db


    def start(self, repository_id):

        run = SyncRun(
            repository_id=repository_id,
            status="RUNNING"
        )

        self.db.add(run)
        self.db.commit()
        self.db.refresh(run)

        return run


    def complete_success(self, run):

        run.status = "SUCCESS"
        run.completed_at = datetime.utcnow()

        self.db.commit()


    def complete_failure(self, run, error):

        self.db.rollback()

        run.status = "FAILED"
        run.error_message = str(error)
        run.completed_at = datetime.utcnow()

        self.db.commit()

