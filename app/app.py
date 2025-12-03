import reflex as rx
from app.components.sidebar import sidebar
from app.components.header import header
from app.components.loading import loading_view
from app.components.error_boundary import error_boundary
from app.components.settings import settings_dialog
from app.views.overview import overview_view
from app.views.users_view import users_view
from app.views.pipelines_view import pipelines_view
from app.states.dashboard_state import DashboardState


def main_content() -> rx.Component:
    """Route content based on active tab or state."""
    return rx.el.div(
        rx.cond(
            DashboardState.has_error & (DashboardState.projects.length() > 0),
            rx.el.div(
                rx.icon("circle-alert", class_name="h-4 w-4 mr-2"),
                rx.el.span(DashboardState.error_message),
                class_name="bg-red-50 border border-red-200 text-red-700 px-4 py-3 rounded-lg mb-6 flex items-center text-sm animate-fade-in",
            ),
        ),
        rx.cond(
            ~DashboardState.initial_load_complete
            & (DashboardState.projects.length() == 0)
            & ~DashboardState.has_error,
            loading_view(),
            rx.cond(
                DashboardState.has_error & (DashboardState.projects.length() == 0),
                error_boundary(),
                rx.match(
                    DashboardState.active_tab,
                    ("overview", overview_view()),
                    ("users", users_view()),
                    ("pipelines", pipelines_view()),
                    overview_view(),
                ),
            ),
        ),
        class_name="w-full",
    )


def index() -> rx.Component:
    return rx.el.div(
        sidebar(),
        rx.el.div(
            header(),
            settings_dialog(),
            rx.el.main(main_content(), class_name="p-6 sm:p-8"),
            class_name="flex-1 ml-64 min-h-screen bg-gray-50",
        ),
        class_name="flex font-['Inter']",
    )


app = rx.App(
    theme=rx.theme(appearance="light"),
    head_components=[
        rx.el.link(rel="preconnect", href="https://fonts.googleapis.com"),
        rx.el.link(rel="preconnect", href="https://fonts.gstatic.com", cross_origin=""),
        rx.el.link(
            href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap",
            rel="stylesheet",
        ),
    ],
)
app.add_page(index, route="/", on_load=DashboardState.on_load)