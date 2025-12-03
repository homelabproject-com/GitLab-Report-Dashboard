import reflex as rx
from app.states.dashboard_state import DashboardState
from app.components.stats_card import stats_card
from app.components.charts import pipeline_history_chart


def pipeline_row(pipeline: dict) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.match(
                pipeline["status"],
                (
                    "success",
                    rx.icon("check_check", class_name="h-5 w-5 text-green-500 mt-0.5"),
                ),
                (
                    "failed",
                    rx.icon("circle_x", class_name="h-5 w-5 text-red-500 mt-0.5"),
                ),
                (
                    "running",
                    rx.icon(
                        "loader", class_name="h-5 w-5 text-blue-500 mt-0.5 animate-spin"
                    ),
                ),
                rx.icon("circle_plus", class_name="h-5 w-5 text-gray-400 mt-0.5"),
            ),
            rx.el.div(
                rx.el.p(
                    f"{pipeline['project_name']} / {pipeline['ref']}",
                    class_name="text-sm font-medium text-gray-900 truncate max-w-[200px]",
                ),
                rx.el.p(
                    f"Commit {pipeline['sha'][:8]} • {pipeline['created_at'][:10]}",
                    class_name="text-xs text-gray-500",
                ),
                class_name="ml-3",
            ),
            class_name="flex items-start",
        ),
        rx.el.span(
            pipeline["status"],
            class_name=rx.match(
                pipeline["status"],
                (
                    "success",
                    "px-2.5 py-0.5 rounded-full text-xs font-medium bg-green-100 text-green-800",
                ),
                (
                    "failed",
                    "px-2.5 py-0.5 rounded-full text-xs font-medium bg-red-100 text-red-800",
                ),
                (
                    "running",
                    "px-2.5 py-0.5 rounded-full text-xs font-medium bg-blue-100 text-blue-800",
                ),
                "px-2.5 py-0.5 rounded-full text-xs font-medium bg-gray-100 text-gray-800",
            ),
        ),
        class_name="flex items-center justify-between py-4 border-b border-gray-100 last:border-0",
    )


def overview_view() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.foreach(DashboardState.stats_overview, stats_card),
            class_name="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8",
        ),
        rx.el.div(pipeline_history_chart(), class_name="mb-8"),
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.h3(
                        "Recent Pipeline Runs",
                        class_name="text-lg font-bold text-gray-900",
                    ),
                    rx.el.button(
                        "View All",
                        on_click=lambda: DashboardState.set_active_tab("pipelines"),
                        class_name="text-sm font-medium text-indigo-600 hover:text-indigo-700",
                    ),
                    class_name="flex items-center justify-between mb-6",
                ),
                rx.el.div(
                    rx.cond(
                        DashboardState.pipelines.length() > 0,
                        rx.foreach(DashboardState.recent_pipelines, pipeline_row),
                        rx.el.div(
                            "No recent pipelines found.",
                            class_name="text-sm text-gray-500 py-4 text-center",
                        ),
                    ),
                    class_name="bg-white rounded-xl border border-gray-200 p-6 shadow-sm h-full",
                ),
                class_name="col-span-1 lg:col-span-3",
            ),
            class_name="grid grid-cols-1 lg:grid-cols-3 gap-6",
        ),
        class_name="animate-fade-in",
    )