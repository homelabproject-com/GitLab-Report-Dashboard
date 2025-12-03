import reflex as rx
from app.states.dashboard_state import DashboardState
from app.components.filters import filter_bar


def status_badge(status: str) -> rx.Component:
    return rx.el.span(
        status,
        class_name=rx.match(
            status,
            (
                "success",
                "px-2.5 py-0.5 rounded-full text-xs font-medium bg-green-100 text-green-800 uppercase",
            ),
            (
                "failed",
                "px-2.5 py-0.5 rounded-full text-xs font-medium bg-red-100 text-red-800 uppercase",
            ),
            (
                "running",
                "px-2.5 py-0.5 rounded-full text-xs font-medium bg-blue-100 text-blue-800 uppercase",
            ),
            (
                "canceled",
                "px-2.5 py-0.5 rounded-full text-xs font-medium bg-gray-100 text-gray-800 uppercase",
            ),
            "px-2.5 py-0.5 rounded-full text-xs font-medium bg-gray-100 text-gray-800 uppercase",
        ),
    )


def pipeline_row(pipeline: dict) -> rx.Component:
    return rx.el.tr(
        rx.el.td(
            rx.el.div(
                rx.el.span(
                    pipeline["project_name"],
                    class_name="text-sm font-medium text-gray-900 block",
                ),
                class_name="flex items-center",
            ),
            class_name="px-6 py-4 whitespace-nowrap",
        ),
        rx.el.td(
            rx.el.div(
                rx.icon("git-branch", class_name="h-4 w-4 text-gray-400 mr-1"),
                rx.el.span(pipeline["ref"], class_name="text-sm text-gray-600"),
                class_name="flex items-center",
            ),
            class_name="px-6 py-4 whitespace-nowrap",
        ),
        rx.el.td(
            rx.el.span(
                pipeline["sha"][:8], class_name="text-sm font-mono text-gray-700"
            ),
            class_name="px-6 py-4 whitespace-nowrap",
        ),
        rx.el.td(
            status_badge(pipeline["status"]), class_name="px-6 py-4 whitespace-nowrap"
        ),
        rx.el.td(
            rx.el.span(f"{pipeline['duration']}s", class_name="text-sm text-gray-600"),
            class_name="px-6 py-4 whitespace-nowrap",
        ),
        rx.el.td(
            rx.el.span(pipeline["created_at"][:10], class_name="text-sm text-gray-600"),
            class_name="px-6 py-4 whitespace-nowrap",
        ),
        rx.el.td(
            rx.el.a(
                "View",
                href=pipeline["web_url"],
                target="_blank",
                class_name="text-sm font-medium text-indigo-600 hover:text-indigo-900",
            ),
            class_name="px-6 py-4 whitespace-nowrap text-right",
        ),
        class_name="hover:bg-gray-50 border-b border-gray-100",
    )


def pipeline_card(pipeline: dict) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.h3(
                    pipeline["project_name"],
                    class_name="text-base font-semibold text-gray-900",
                ),
                rx.el.div(
                    rx.icon("git-branch", class_name="h-4 w-4 text-gray-400 mr-1"),
                    rx.el.span(pipeline["ref"], class_name="text-sm text-gray-600"),
                    class_name="flex items-center mt-1",
                ),
            ),
            status_badge(pipeline["status"]),
            class_name="flex justify-between items-start mb-4",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    "Commit", class_name="text-xs text-gray-500 uppercase tracking-wide"
                ),
                rx.el.p(
                    pipeline["sha"][:8], class_name="text-sm font-mono text-gray-700"
                ),
                class_name="flex flex-col",
            ),
            rx.el.div(
                rx.el.p(
                    "Duration",
                    class_name="text-xs text-gray-500 uppercase tracking-wide",
                ),
                rx.el.p(f"{pipeline['duration']}s", class_name="text-sm text-gray-700"),
                class_name="flex flex-col",
            ),
            rx.el.div(
                rx.el.p(
                    "Ran At", class_name="text-xs text-gray-500 uppercase tracking-wide"
                ),
                rx.el.p(
                    pipeline["created_at"][:10], class_name="text-sm text-gray-700"
                ),
                class_name="flex flex-col",
            ),
            class_name="grid grid-cols-3 gap-4 mb-4",
        ),
        rx.el.div(
            rx.el.a(
                "View Pipeline",
                href=pipeline["web_url"],
                target="_blank",
                class_name="text-sm text-center w-full block py-2 text-gray-700 bg-gray-50 rounded-lg hover:bg-gray-100 border border-gray-200 transition-colors",
            )
        ),
        class_name="p-5 bg-white rounded-xl border border-gray-200 shadow-sm hover:shadow-md transition-all",
    )


def pipelines_table() -> rx.Component:
    return rx.el.div(
        rx.el.table(
            rx.el.thead(
                rx.el.tr(
                    rx.el.th(
                        "Project",
                        class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                    ),
                    rx.el.th(
                        "Branch",
                        class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                    ),
                    rx.el.th(
                        "Commit",
                        class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                    ),
                    rx.el.th(
                        "Status",
                        class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                    ),
                    rx.el.th(
                        "Duration",
                        class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                    ),
                    rx.el.th(
                        "Created",
                        class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                    ),
                    rx.el.th(
                        "Actions",
                        class_name="px-6 py-3 text-right text-xs font-medium text-gray-500 uppercase tracking-wider",
                    ),
                    class_name="bg-gray-50 border-b border-gray-200",
                )
            ),
            rx.el.tbody(
                rx.foreach(DashboardState.filtered_pipelines, pipeline_row),
                class_name="bg-white divide-y divide-gray-200",
            ),
            class_name="min-w-full divide-y divide-gray-200",
        ),
        class_name="overflow-x-auto rounded-lg border border-gray-200 shadow-sm",
    )


def pipelines_view() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.h2("Pipelines", class_name="text-xl font-bold text-gray-900"),
            rx.el.p(
                "Monitor CI/CD jobs from your recent projects.",
                class_name="text-gray-500 text-sm mt-1",
            ),
            class_name="mb-6",
        ),
        filter_bar(),
        rx.cond(
            DashboardState.filtered_pipelines.length() > 0,
            rx.cond(
                DashboardState.view_mode == "list",
                pipelines_table(),
                rx.el.div(
                    rx.foreach(DashboardState.filtered_pipelines, pipeline_card),
                    class_name="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6",
                ),
            ),
            rx.el.div(
                rx.icon("git-merge", class_name="h-12 w-12 text-gray-300 mb-4"),
                rx.el.h3(
                    "No Pipelines Found", class_name="text-lg font-medium text-gray-900"
                ),
                rx.el.p(
                    "Try adjusting your filters or check your project permissions.",
                    class_name="text-gray-500",
                ),
                class_name="flex flex-col items-center justify-center py-20 bg-white rounded-xl border border-gray-200 border-dashed",
            ),
        ),
    )