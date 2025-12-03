import reflex as rx
from app.states.dashboard_state import DashboardState


def view_mode_toggle() -> rx.Component:
    return rx.el.div(
        rx.el.button(
            rx.icon("layout-grid", class_name="h-4 w-4"),
            on_click=DashboardState.set_view_mode("grid"),
            class_name=rx.cond(
                DashboardState.view_mode == "grid",
                "p-2 rounded-l-md bg-indigo-100 text-indigo-600 border border-indigo-200",
                "p-2 rounded-l-md bg-white text-gray-500 border border-gray-300 hover:bg-gray-50",
            ),
            title="Grid View",
        ),
        rx.el.button(
            rx.icon("list", class_name="h-4 w-4"),
            on_click=DashboardState.set_view_mode("list"),
            class_name=rx.cond(
                DashboardState.view_mode == "list",
                "p-2 rounded-r-md bg-indigo-100 text-indigo-600 border border-indigo-200 border-l-0",
                "p-2 rounded-r-md bg-white text-gray-500 border border-gray-300 hover:bg-gray-50 border-l-0",
            ),
            title="Table View",
        ),
        class_name="flex items-center",
    )


def filter_bar() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.icon("filter", class_name="h-4 w-4 text-gray-500 mr-2"),
                rx.el.span(
                    "Filters:", class_name="text-sm font-medium text-gray-700 mr-4"
                ),
                class_name="flex items-center mb-2 sm:mb-0",
            ),
            rx.el.div(
                rx.el.input(
                    placeholder=rx.cond(
                        DashboardState.active_tab == "users",
                        "Search Users...",
                        "Filter by Group ID...",
                    ),
                    on_change=DashboardState.set_group_filter,
                    class_name="text-sm border-gray-300 rounded-md shadow-sm focus:border-indigo-500 focus:ring-indigo-500 h-9 bg-white px-3 py-1 min-w-[200px] mr-2",
                    default_value=DashboardState.group_filter,
                ),
                rx.cond(
                    DashboardState.active_tab == "pipelines",
                    rx.fragment(
                        rx.el.select(
                            rx.el.option("All Projects", value="all"),
                            rx.foreach(
                                DashboardState.unique_projects,
                                lambda p: rx.el.option(p["name"], value=p["id"]),
                            ),
                            value=DashboardState.selected_project_id,
                            on_change=DashboardState.set_project_filter,
                            class_name="text-sm border-gray-300 rounded-md shadow-sm focus:border-indigo-500 focus:ring-indigo-500 h-9 bg-white px-3 py-1 min-w-[150px] mr-2",
                        ),
                        rx.el.select(
                            rx.el.option("All Statuses", value="all"),
                            rx.el.option("Success", value="success"),
                            rx.el.option("Failed", value="failed"),
                            rx.el.option("Running", value="running"),
                            value=DashboardState.status_filter,
                            on_change=DashboardState.set_status_filter,
                            class_name="text-sm border-gray-300 rounded-md shadow-sm focus:border-indigo-500 focus:ring-indigo-500 h-9 bg-white px-3 py-1 min-w-[120px]",
                        ),
                    ),
                ),
                class_name="flex flex-col sm:flex-row items-center gap-2",
            ),
            class_name="flex flex-col sm:flex-row items-start sm:items-center",
        ),
        view_mode_toggle(),
        class_name="flex flex-col lg:flex-row lg:items-center justify-between bg-white p-3 rounded-lg border border-gray-200 mb-6 gap-4",
    )