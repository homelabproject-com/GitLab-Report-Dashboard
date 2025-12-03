import reflex as rx
from app.states.dashboard_state import DashboardState


def header() -> rx.Component:
    return rx.el.header(
        rx.el.div(
            rx.el.div(
                rx.el.h2(
                    DashboardState.active_tab.capitalize(),
                    class_name="text-2xl font-bold text-gray-900",
                ),
                class_name="flex items-center",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.button(
                        rx.icon("refresh-cw", class_name="h-4 w-4 mr-2"),
                        "Refresh",
                        on_click=DashboardState.manual_refresh,
                        class_name="flex items-center px-3 py-2 text-sm font-medium text-gray-700 bg-white border border-gray-300 rounded-lg hover:bg-gray-50 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-indigo-500 mr-2",
                    ),
                    rx.el.button(
                        rx.icon("flag_triangle_right", class_name="h-4 w-4 mr-2"),
                        "Test Error",
                        on_click=DashboardState.simulate_error,
                        class_name="flex items-center px-3 py-2 text-sm font-medium text-red-700 bg-red-50 border border-red-200 rounded-lg hover:bg-red-100 mr-4",
                    ),
                    class_name="flex items-center",
                ),
                rx.el.div(
                    rx.el.span(
                        f"Updated: {DashboardState.last_updated}",
                        class_name="text-xs text-gray-400 mr-4 hidden sm:block",
                    ),
                    rx.el.button(
                        rx.icon("bell", class_name="h-5 w-5 text-gray-500"),
                        class_name="p-2 rounded-full hover:bg-gray-100 relative mr-2",
                    ),
                    rx.el.button(
                        rx.icon("settings", class_name="h-5 w-5 text-gray-500"),
                        on_click=DashboardState.set_settings_open(True),
                        class_name="p-2 rounded-full hover:bg-gray-100 relative",
                    ),
                    class_name="flex items-center",
                ),
                class_name="flex items-center",
            ),
            class_name="flex items-center justify-between h-16 px-6 sm:px-8 bg-white border-b border-gray-200",
        ),
        class_name="sticky top-0 z-10",
    )