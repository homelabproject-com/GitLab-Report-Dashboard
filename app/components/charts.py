import reflex as rx
from app.states.dashboard_state import DashboardState


def custom_legend() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(class_name="w-3 h-3 bg-[#22c55e] rounded mr-2"),
            rx.el.span("Success", class_name="text-xs text-gray-600"),
            class_name="flex items-center mr-4",
        ),
        rx.el.div(
            rx.el.div(class_name="w-3 h-3 bg-[#ef4444] rounded mr-2"),
            rx.el.span("Failed", class_name="text-xs text-gray-600"),
            class_name="flex items-center mr-4",
        ),
        rx.el.div(
            rx.el.div(class_name="w-3 h-3 bg-[#94a3b8] rounded mr-2"),
            rx.el.span("Other", class_name="text-xs text-gray-600"),
            class_name="flex items-center",
        ),
        class_name="flex items-center justify-center mt-4",
    )


def pipeline_history_chart() -> rx.Component:
    return rx.el.div(
        rx.el.h3("Pipeline History", class_name="text-lg font-bold text-gray-900 mb-4"),
        rx.el.div(
            rx.recharts.bar_chart(
                rx.recharts.cartesian_grid(stroke_dasharray="3 3", vertical=False),
                rx.recharts.x_axis(data_key="name", font_size=12),
                rx.recharts.y_axis(font_size=12),
                rx.recharts.tooltip(),
                rx.recharts.bar(
                    data_key="success",
                    name="Success",
                    fill="#22c55e",
                    radius=[4, 4, 0, 0],
                    stack_id="a",
                ),
                rx.recharts.bar(
                    data_key="failed",
                    name="Failed",
                    fill="#ef4444",
                    radius=[4, 4, 0, 0],
                    stack_id="a",
                ),
                rx.recharts.bar(
                    data_key="other",
                    name="Other",
                    fill="#94a3b8",
                    radius=[4, 4, 0, 0],
                    stack_id="a",
                ),
                data=DashboardState.pipeline_history_data,
                width="100%",
                height=300,
                margin={"left": -20, "right": 0, "top": 0, "bottom": 0},
            ),
            class_name="w-full h-[300px]",
        ),
        custom_legend(),
        class_name="bg-white p-6 rounded-xl border border-gray-200 shadow-sm",
    )