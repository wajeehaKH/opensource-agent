from sqlalchemy import (
    Column,
    Integer,
    BigInteger,
    String,
    Boolean,
    Text,
    DateTime,
    ForeignKey
)


from sqlalchemy.orm import relationship
from datetime import datetime

from .base import Base


from sqlalchemy import Column, Integer, String, Text, ForeignKey
from sqlalchemy.orm import relationship


class Repository(Base):
    __tablename__ = "repositories"

    id = Column(Integer, primary_key=True, index=True)

    owner = Column(String, nullable=False)
    name = Column(String, nullable=False)

    url = Column(String)
    category = Column(String, nullable=True)

    description = Column(Text)
    language = Column(String(100))
    full_name = Column(String, unique=True, nullable=False)
    stars_count = Column(Integer, default=0)

    issues = relationship(
        "Issue",
        back_populates="repository",
        cascade="all, delete"
    )

class Issue(Base):

    __tablename__ = "issues"

    id = Column(
        Integer,
        primary_key=True
    )

    github_issue_id = Column(
        BigInteger,
        unique=True,
        nullable=False
    )

    repository_id = Column(
        Integer,
        ForeignKey("repositories.id")
    )

    title = Column(String(300))

    description = Column(Text)

    issue_url = Column(Text)

    state = Column(String(50))

    labels = Column(Text)

    has_assignee = Column(Boolean)

    created_at = Column(DateTime)

    updated_at = Column(DateTime)
    
    ai_summary = Column(Text)

    ai_category = Column(String(100))

    ai_priority = Column(String(50))

    ai_analyzed = Column(Boolean, default=False)



    repository = relationship(
        "Repository",
        back_populates="issues"
    )


class SyncRun(Base):

    __tablename__ = "sync_runs"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    repository_id = Column(
        Integer,
        ForeignKey("repositories.id")
    )

    status = Column(
        String(50),
        nullable=False
    )

    error_message = Column(
        Text
    )

    started_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    completed_at = Column(
        DateTime
    )


    repository = relationship(
        "Repository"
    )


class TrackedRepository(Base):

    __tablename__ = "tracked_repositories"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    owner = Column(
        String(100),
        nullable=False
    )

    name = Column(
        String(100),
        nullable=False
    )

    category = Column(
        String(100)
    )

    active = Column(
        Boolean,
        default=True
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )


