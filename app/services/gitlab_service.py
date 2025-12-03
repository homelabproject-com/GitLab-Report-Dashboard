import os
import gitlab
import logging
from typing import Optional
from datetime import datetime
from operator import itemgetter


class GitLabService:
    def __init__(self):
        self.url = os.getenv("GITLAB_URL", "https://gitlab.com")
        if self.url.endswith("/api/v4"):
            self.url = self.url[:-7]
        self.token = os.getenv("GITLAB_TOKEN")
        self.gl = None
        self.is_connected = False

    def connect(self) -> bool:
        if not self.token:
            logging.error("GITLAB_TOKEN not found in environment variables")
            return False
        try:
            self.gl = gitlab.Gitlab(url=self.url, private_token=self.token)
            self.gl.auth()
            self.is_connected = True
            return True
        except Exception as e:
            logging.exception(f"Failed to connect to GitLab: {e}")
            self.is_connected = False
            return False

    def get_projects(self, limit: int = 10) -> list[dict[str, str | int | bool | None]]:
        if not self.is_connected and (not self.connect()):
            return []
        try:
            projects = self.gl.projects.list(
                get_all=False, per_page=limit, order_by="last_activity_at"
            )
            return [
                {
                    "id": p.id,
                    "name": p.name,
                    "path_with_namespace": p.path_with_namespace,
                    "web_url": p.web_url,
                    "last_activity_at": p.last_activity_at,
                    "avatar_url": p.avatar_url,
                }
                for p in projects
            ]
        except Exception as e:
            logging.exception(f"Error fetching projects: {e}")
            return []

    def get_users(self, limit: int = 20) -> list[dict[str, str | int | bool | None]]:
        if not self.is_connected and (not self.connect()):
            return []
        try:
            users = self.gl.users.list(get_all=False, per_page=limit)
            return [
                {
                    "id": u.id,
                    "username": u.username,
                    "name": u.name,
                    "state": u.state,
                    "avatar_url": u.avatar_url,
                    "web_url": u.web_url,
                }
                for u in users
            ]
        except Exception as e:
            logging.exception(f"Error fetching users: {e}")
            return []

    def get_pipelines(
        self, limit: int = 20
    ) -> list[dict[str, str | int | bool | None]]:
        if not self.is_connected and (not self.connect()):
            return []
        all_pipelines = []
        try:
            projects = self.gl.projects.list(
                get_all=False, per_page=5, order_by="last_activity_at"
            )
            for project in projects:
                pipelines = project.pipelines.list(get_all=False, per_page=5)
                for p in pipelines:
                    all_pipelines.append(
                        {
                            "id": p.id,
                            "project_id": project.id,
                            "project_name": project.name,
                            "status": p.status,
                            "ref": p.ref,
                            "sha": p.sha,
                            "web_url": p.web_url,
                            "created_at": p.created_at,
                            "updated_at": p.updated_at,
                            "duration": getattr(p, "duration", 0),
                        }
                    )
            all_pipelines.sort(key=itemgetter("created_at"), reverse=True)
            return all_pipelines[:limit]
        except Exception as e:
            logging.exception(f"Error fetching pipelines: {e}")
            return []