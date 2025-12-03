import reflex as rx
from app.states.dashboard_state import DashboardState
from app.components.filters import filter_bar


def user_row(user: dict) -> rx.Component:
    return rx.el.tr(
        rx.el.td(
            rx.image(
                src=user["avatar_url"],
                class_name="h-10 w-10 rounded-full bg-gray-100 border border-gray-200",
                fallback_src="/placeholder.svg",
            ),
            class_name="px-6 py-4 whitespace-nowrap",
        ),
        rx.el.td(
            rx.el.span(user["name"], class_name="text-sm font-medium text-gray-900"),
            class_name="px-6 py-4 whitespace-nowrap",
        ),
        rx.el.td(
            rx.el.span(f"@{user['username']}", class_name="text-sm text-gray-500"),
            class_name="px-6 py-4 whitespace-nowrap",
        ),
        rx.el.td(
            rx.el.span(
                user["state"],
                class_name=rx.cond(
                    user["state"] == "active",
                    "px-2.5 py-0.5 rounded-full text-xs font-medium bg-green-100 text-green-800",
                    "px-2.5 py-0.5 rounded-full text-xs font-medium bg-gray-100 text-gray-800",
                ),
            ),
            class_name="px-6 py-4 whitespace-nowrap",
        ),
        rx.el.td(
            rx.el.a(
                "View Profile",
                href=user["web_url"],
                target="_blank",
                class_name="text-sm text-indigo-600 hover:text-indigo-900 font-medium",
            ),
            class_name="px-6 py-4 whitespace-nowrap text-right",
        ),
        class_name="hover:bg-gray-50 border-b border-gray-100",
    )


def user_card(user: dict) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.image(
                src=user["avatar_url"],
                class_name="h-12 w-12 rounded-full bg-gray-100 border border-gray-200",
                fallback_src="/placeholder.svg",
            ),
            rx.el.div(
                rx.el.h3(
                    user["name"], class_name="text-base font-semibold text-gray-900"
                ),
                rx.el.p(f"@{user['username']}", class_name="text-sm text-gray-500"),
                class_name="ml-4 flex-1",
            ),
            rx.el.span(
                user["state"],
                class_name=rx.cond(
                    user["state"] == "active",
                    "px-2.5 py-0.5 rounded-full text-xs font-medium bg-green-100 text-green-800",
                    "px-2.5 py-0.5 rounded-full text-xs font-medium bg-gray-100 text-gray-800",
                ),
            ),
            class_name="flex items-center",
        ),
        rx.el.div(
            rx.el.a(
                "View Profile",
                href=user["web_url"],
                target="_blank",
                class_name="text-sm text-indigo-600 hover:text-indigo-800 font-medium",
            ),
            class_name="mt-4 flex justify-end",
        ),
        class_name="p-5 bg-white rounded-xl border border-gray-200 shadow-sm hover:shadow-md transition-all",
    )


def users_table() -> rx.Component:
    return rx.el.div(
        rx.el.table(
            rx.el.thead(
                rx.el.tr(
                    rx.el.th(
                        "Avatar",
                        class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                    ),
                    rx.el.th(
                        "Name",
                        class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                    ),
                    rx.el.th(
                        "Username",
                        class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                    ),
                    rx.el.th(
                        "State",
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
                rx.foreach(DashboardState.filtered_users, user_row),
                class_name="bg-white divide-y divide-gray-200",
            ),
            class_name="min-w-full divide-y divide-gray-200",
        ),
        class_name="overflow-x-auto rounded-lg border border-gray-200 shadow-sm",
    )


def users_view() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.h2("User Management", class_name="text-xl font-bold text-gray-900"),
            rx.el.p(
                "View users across your GitLab instance.",
                class_name="text-gray-500 text-sm mt-1",
            ),
            class_name="mb-6",
        ),
        filter_bar(),
        rx.cond(
            DashboardState.filtered_users.length() > 0,
            rx.cond(
                DashboardState.view_mode == "list",
                users_table(),
                rx.el.div(
                    rx.foreach(DashboardState.filtered_users, user_card),
                    class_name="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6",
                ),
            ),
            rx.el.div(
                rx.icon("users", class_name="h-12 w-12 text-gray-300 mb-4"),
                rx.el.h3(
                    "No Users Found", class_name="text-lg font-medium text-gray-900"
                ),
                rx.el.p(
                    "Ensure your token has permission to read users.",
                    class_name="text-gray-500",
                ),
                class_name="flex flex-col items-center justify-center py-20 bg-white rounded-xl border border-gray-200 border-dashed",
            ),
        ),
    )