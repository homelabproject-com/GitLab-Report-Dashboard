import reflex as rx
from app.states.dashboard_state import DashboardState


def settings_dialog() -> rx.Component:
    return rx.radix.primitives.dialog.root(
        rx.radix.primitives.dialog.portal(
            rx.radix.primitives.dialog.overlay(
                class_name="fixed inset-0 bg-black/50 backdrop-blur-sm z-40"
            ),
            rx.radix.primitives.dialog.content(
                rx.el.div(
                    rx.el.h3(
                        "Dashboard Settings",
                        class_name="text-lg font-semibold text-gray-900",
                    ),
                    rx.radix.primitives.dialog.close(
                        rx.icon("x", class_name="h-5 w-5 text-gray-500 cursor-pointer")
                    ),
                    class_name="flex items-center justify-between mb-4",
                ),
                rx.el.div(
                    rx.el.div(
                        rx.el.label(
                            "Auto Refresh",
                            class_name="text-sm font-medium text-gray-700 mb-1 block",
                        ),
                        rx.el.p(
                            "Automatically refresh data from GitLab API.",
                            class_name="text-xs text-gray-500 mb-3",
                        ),
                        rx.el.div(
                            rx.el.label(
                                rx.el.input(
                                    type="checkbox",
                                    checked=DashboardState.auto_refresh_enabled,
                                    on_change=DashboardState.toggle_auto_refresh,
                                    class_name="sr-only peer",
                                ),
                                rx.el.div(
                                    class_name="w-11 h-6 bg-gray-200 peer-focus:outline-none peer-focus:ring-4 peer-focus:ring-indigo-300 rounded-full peer peer-checked:after:translate-x-full rtl:peer-checked:after:-translate-x-full peer-checked:after:border-white after:content-[''] after:absolute after:top-[2px] after:start-[2px] after:bg-white after:border-gray-300 after:border after:rounded-full after:h-5 after:w-5 after:transition-all peer-checked:bg-indigo-600"
                                ),
                                class_name="relative inline-flex items-center cursor-pointer",
                            )
                        ),
                        class_name="mb-6",
                    ),
                    rx.cond(
                        DashboardState.auto_refresh_enabled,
                        rx.el.div(
                            rx.el.label(
                                "Refresh Interval (seconds)",
                                class_name="text-sm font-medium text-gray-700 mb-1 block",
                            ),
                            rx.el.select(
                                rx.el.option("15 seconds", value="15"),
                                rx.el.option("30 seconds", value="30"),
                                rx.el.option("1 minute", value="60"),
                                rx.el.option("5 minutes", value="300"),
                                value=DashboardState.refresh_interval.to_string(),
                                on_change=DashboardState.set_refresh_interval,
                                class_name="block w-full rounded-md border-gray-300 shadow-sm focus:border-indigo-500 focus:ring-indigo-500 sm:text-sm p-2 border",
                            ),
                            class_name="animate-fade-in",
                        ),
                    ),
                    class_name="space-y-4",
                ),
                class_name="fixed top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 bg-white rounded-xl shadow-2xl p-6 w-full max-w-md z-50 focus:outline-none",
            ),
        ),
        open=DashboardState.settings_open,
        on_open_change=DashboardState.set_settings_open,
    )