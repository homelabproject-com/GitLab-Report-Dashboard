import reflex as rx
import asyncio
import logging
from datetime import datetime
from typing import TypedDict, Optional
from app.services.gitlab_service import GitLabService


class NavItem(TypedDict):
    label: str
    icon: str
    id: str


class StatData(TypedDict):
    title: str
    value: str
    trend: str
    trend_up: bool
    icon: str
    color: str


class GLProject(TypedDict):
    id: int
    name: str
    path_with_namespace: str
    web_url: str
    last_activity_at: str
    avatar_url: Optional[str]


class GLUser(TypedDict):
    id: int
    username: str
    name: str
    state: str
    avatar_url: str
    web_url: str


class GLPipeline(TypedDict):
    id: int
    project_id: int
    project_name: str
    status: str
    ref: str
    sha: str
    web_url: str
    created_at: str
    updated_at: str
    duration: Optional[int]


class DashboardState(rx.State):
    active_tab: str = "overview"
    is_sidebar_open: bool = True
    initial_load_complete: bool = False
    is_loading: bool = False
    has_error: bool = False
    error_message: str = ""
    projects: list[GLProject] = []
    users: list[GLUser] = []
    pipelines: list[GLPipeline] = []
    selected_project_id: str = "all"
    status_filter: str = "all"
    group_filter: str = ""
    view_mode: str = "grid"
    auto_refresh_enabled: bool = False
    refresh_interval: int = 30
    settings_open: bool = False
    last_updated: str = "Never"
    nav_items: list[NavItem] = [
        {"label": "Overview", "icon": "layout-dashboard", "id": "overview"},
        {"label": "Users", "icon": "users", "id": "users"},
        {"label": "Pipelines", "icon": "git-merge", "id": "pipelines"},
    ]

    @rx.var
    def unique_projects(self) -> list[dict[str, str]]:
        """Get unique projects for the filter dropdown."""
        seen = set()
        unique = []
        for p in self.projects:
            if p["name"] not in seen:
                seen.add(p["name"])
                unique.append({"id": str(p["id"]), "name": p["name"]})
        return unique

    @rx.var
    def filtered_pipelines(self) -> list[GLPipeline]:
        """Filter pipelines based on selected project, status, and group."""
        filtered = self.pipelines
        if self.selected_project_id != "all":
            filtered = [
                p for p in filtered if str(p["project_id"]) == self.selected_project_id
            ]
        if self.status_filter != "all":
            filtered = [p for p in filtered if p["status"] == self.status_filter]
        if self.group_filter:
            project_map = {
                p["id"]: p.get("path_with_namespace", "") for p in self.projects
            }
            filtered = [
                p
                for p in filtered
                if self.group_filter.lower()
                in project_map.get(p["project_id"], "").lower()
            ]
        return filtered

    @rx.var
    def filtered_users(self) -> list[GLUser]:
        """Filter users based on group/name filter."""
        if not self.group_filter:
            return self.users
        search = self.group_filter.lower()
        return [
            u
            for u in self.users
            if search in u["name"].lower() or search in u["username"].lower()
        ]

    @rx.var
    def pipeline_history_data(self) -> list[dict[str, str | int]]:
        """Aggregate pipeline data for the chart."""
        data_map = {}
        for p in self.pipelines:
            date = p["created_at"][:10]
            if date not in data_map:
                data_map[date] = {"name": date, "success": 0, "failed": 0, "other": 0}
            if p["status"] == "success":
                data_map[date]["success"] += 1
            elif p["status"] == "failed":
                data_map[date]["failed"] += 1
            else:
                data_map[date]["other"] += 1
        result = list(data_map.values())
        result.sort(key=lambda x: x["name"])
        return result

    @rx.var
    def stats_overview(self) -> list[StatData]:
        """Computed stats based on real data."""
        total_pipelines = len(self.pipelines)
        successful_pipelines = len(
            [p for p in self.pipelines if p["status"] == "success"]
        )
        success_rate = (
            successful_pipelines / total_pipelines * 100 if total_pipelines > 0 else 0
        )
        active_runners = 8
        durations = [p["duration"] for p in self.pipelines if p.get("duration")]
        avg_duration_seconds = sum(durations) / len(durations) if durations else 0
        avg_duration_min = int(avg_duration_seconds // 60)
        avg_duration_sec = int(avg_duration_seconds % 60)
        return [
            {
                "title": "Recent Pipelines",
                "value": str(total_pipelines),
                "trend": "Last 20 runs",
                "trend_up": True,
                "icon": "play-circle",
                "color": "text-blue-600",
            },
            {
                "title": "Success Rate",
                "value": f"{success_rate:.1f}%",
                "trend": "Based on recent activity",
                "trend_up": success_rate > 80,
                "icon": "check-circle",
                "color": "text-green-600",
            },
            {
                "title": "Active Runners",
                "value": str(active_runners),
                "trend": "Estimated",
                "trend_up": True,
                "icon": "cpu",
                "color": "text-purple-600",
            },
            {
                "title": "Avg Duration",
                "value": f"{avg_duration_min}m {avg_duration_sec}s",
                "trend": "Last 20 runs",
                "trend_up": False,
                "icon": "clock",
                "color": "text-orange-600",
            },
        ]

    @rx.var
    def recent_pipelines(self) -> list[GLPipeline]:
        """Return the first 5 pipelines for overview."""
        return self.pipelines[:5]

    @rx.event
    def set_active_tab(self, tab_id: str):
        self.active_tab = tab_id
        self.has_error = False

    @rx.event
    def toggle_sidebar(self):
        self.is_sidebar_open = not self.is_sidebar_open

    @rx.event
    def set_project_filter(self, value: str):
        self.selected_project_id = value

    @rx.event
    def set_status_filter(self, value: str):
        self.status_filter = value

    @rx.event
    def set_group_filter(self, value: str):
        self.group_filter = value

    @rx.event
    def set_view_mode(self, mode: str):
        self.view_mode = mode

    @rx.event
    def toggle_auto_refresh(self, enabled: bool):
        self.auto_refresh_enabled = enabled

    @rx.event
    def set_refresh_interval(self, interval: str):
        self.refresh_interval = int(interval)

    @rx.event
    def set_settings_open(self, value: bool):
        self.settings_open = value

    @rx.event
    def manual_refresh(self):
        """Trigger a manual refresh with loading state."""
        return DashboardState.refresh_data

    @rx.event(background=True)
    async def refresh_data(self):
        """Fetch all data from GitLab background task."""
        async with self:
            self.is_loading = True
            self.has_error = False
        try:

            @rx.event
            def fetch_all_sync():
                service = GitLabService()
                p = service.get_projects(limit=100)
                u = service.get_users(limit=20)
                pipe = service.get_pipelines(limit=50)
                return (p, u, pipe, service.is_connected)

            loop = asyncio.get_running_loop()
            projects, users, pipelines, is_connected = await loop.run_in_executor(
                None, fetch_all_sync
            )
            async with self:
                self.projects = projects
                self.users = users
                self.pipelines = pipelines
                self.initial_load_complete = True
                self.last_updated = datetime.now().strftime("%H:%M:%S")
                if not is_connected and (not projects):
                    self.has_error = True
                    self.error_message = "Could not connect to GitLab API. Check GITLAB_TOKEN and GITLAB_URL environment variables."
                else:
                    self.has_error = False
                    self.error_message = ""
                self.is_loading = False
        except Exception as e:
            logging.exception(f"An unexpected error occurred during refresh: {e}")
            async with self:
                self.has_error = True
                self.error_message = f"An unexpected error occurred: {str(e)}"
                self.is_loading = False

    @rx.event(background=True)
    async def auto_refresh_loop(self):
        """Background task for auto-refreshing data."""
        while True:
            async with self:
                should_refresh = self.auto_refresh_enabled
                interval = self.refresh_interval
            if should_refresh:
                await asyncio.sleep(interval)
                yield DashboardState.refresh_data
            else:
                await asyncio.sleep(1)

    @rx.event(background=True)
    async def simulate_error(self):
        """Kept for testing UI error states manually."""
        async with self:
            self.is_loading = True
            self.has_error = False
        await asyncio.sleep(1)
        async with self:
            self.is_loading = False
            self.has_error = True
            self.error_message = "Failed to fetch data from GitLab API. Please check your connection or API token."

    @rx.event
    def retry_action(self):
        return DashboardState.refresh_data

    @rx.event
    def on_load(self):
        """Called when page loads."""
        return [DashboardState.refresh_data, DashboardState.auto_refresh_loop]