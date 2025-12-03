import reflex as rx
from app.states.dashboard_state import DashboardState, NavItem


def sidebar_item(item: NavItem) -> rx.Component:
    """A single navigation item in the sidebar."""
    is_active = DashboardState.active_tab == item["id"]
    return rx.el.button(
        rx.icon(
            item["icon"],
            class_name=rx.cond(
                is_active,
                "h-5 w-5 mr-3 text-indigo-600",
                "h-5 w-5 mr-3 text-gray-500 group-hover:text-gray-900",
            ),
        ),
        rx.el.span(
            item["label"],
            class_name=rx.cond(
                is_active,
                "font-medium text-indigo-600",
                "font-medium text-gray-600 group-hover:text-gray-900",
            ),
        ),
        on_click=DashboardState.set_active_tab(item["id"]),
        class_name=rx.cond(
            is_active,
            "flex items-center w-full px-3 py-2.5 rounded-lg bg-indigo-50 mb-1 transition-colors",
            "flex items-center w-full px-3 py-2.5 rounded-lg hover:bg-gray-50 mb-1 transition-colors group",
        ),
    )


def sidebar() -> rx.Component:
    """The main sidebar component."""
    return rx.el.aside(
        rx.el.div(
            rx.icon("gitlab", class_name="h-8 w-8 text-orange-600 mr-3"),
            rx.el.span("GitLab Dash", class_name="text-xl font-bold text-gray-900"),
            class_name="flex items-center h-16 px-6 border-b border-gray-200",
        ),
        rx.el.nav(
            rx.el.div(
                rx.el.p(
                    "MENU",
                    class_name="px-3 text-xs font-semibold text-gray-400 uppercase tracking-wider mb-2 mt-6",
                ),
                rx.foreach(DashboardState.nav_items, sidebar_item),
                class_name="px-3",
            ),
            class_name="flex-1 overflow-y-auto py-4",
        ),
        rx.el.div(
            rx.el.div(
                rx.image(
                    src="https://api.dicebear.com/9.x/notionists/svg?seed=Alex",
                    class_name="h-9 w-9 rounded-full bg-gray-100",
                ),
                rx.el.div(
                    rx.el.p(
                        "Admin User", class_name="text-sm font-medium text-gray-900"
                    ),
                    rx.el.p("admin@example.com", class_name="text-xs text-gray-500"),
                    class_name="ml-3",
                ),
                class_name="flex items-center",
            ),
            class_name="p-4 border-t border-gray-200",
        ),
        class_name="flex flex-col w-64 bg-white border-r border-gray-200 h-screen fixed left-0 top-0 z-20",
    )