import reflex as rx
from app.states.dashboard_state import DashboardState


def error_boundary() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.icon("badge_alert", class_name="h-10 w-10 text-red-500 mb-4"),
                class_name="flex justify-center",
            ),
            rx.el.h3(
                "Unable to load data",
                class_name="text-lg font-semibold text-gray-900 text-center mb-2",
            ),
            rx.el.p(
                DashboardState.error_message,
                class_name="text-sm text-gray-500 text-center mb-6 max-w-md",
            ),
            rx.el.div(
                rx.el.button(
                    "Try Again",
                    on_click=DashboardState.retry_action,
                    class_name="px-4 py-2 bg-indigo-600 text-white text-sm font-medium rounded-lg hover:bg-indigo-700 transition-colors",
                ),
                class_name="flex justify-center",
            ),
            class_name="bg-white p-8 rounded-xl border border-red-100 shadow-sm max-w-lg w-full",
        ),
        class_name="flex items-center justify-center h-[60vh] w-full",
    )