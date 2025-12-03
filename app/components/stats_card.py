import reflex as rx
from app.states.dashboard_state import StatData


def stats_card(data: StatData) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.p(data["title"], class_name="text-sm font-medium text-gray-500"),
                rx.icon(data["icon"], class_name=f"h-5 w-5 {data['color']}"),
                class_name="flex items-center justify-between mb-2",
            ),
            rx.el.div(
                rx.el.h3(data["value"], class_name="text-2xl font-bold text-gray-900"),
                rx.el.div(
                    rx.icon(
                        rx.cond(data["trend_up"], "trending-up", "trending-down"),
                        class_name=rx.cond(
                            data["trend_up"],
                            "h-4 w-4 text-green-500 mr-1",
                            "h-4 w-4 text-red-500 mr-1",
                        ),
                    ),
                    rx.el.span(
                        data["trend"],
                        class_name=rx.cond(
                            data["trend_up"],
                            "text-xs font-medium text-green-600",
                            "text-xs font-medium text-red-600",
                        ),
                    ),
                    class_name="flex items-center mt-1",
                ),
            ),
        ),
        class_name="p-5 bg-white rounded-xl border border-gray-200 shadow-sm hover:shadow-md transition-shadow",
    )