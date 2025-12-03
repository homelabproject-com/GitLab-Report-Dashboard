import reflex as rx


def loading_card_skeleton() -> rx.Component:
    return rx.el.div(
        rx.el.div(class_name="h-4 w-24 bg-gray-200 rounded animate-pulse mb-4"),
        rx.el.div(class_name="h-8 w-16 bg-gray-200 rounded animate-pulse mb-2"),
        rx.el.div(class_name="h-3 w-32 bg-gray-200 rounded animate-pulse"),
        class_name="p-5 bg-white rounded-xl border border-gray-200",
    )


def loading_table_skeleton() -> rx.Component:
    return rx.el.div(
        rx.el.div(class_name="h-8 w-48 bg-gray-200 rounded animate-pulse mb-6"),
        rx.el.div(
            rx.foreach(
                list(range(5)),
                lambda i: rx.el.div(
                    rx.el.div(class_name="h-4 w-8 bg-gray-200 rounded animate-pulse"),
                    rx.el.div(class_name="h-4 w-32 bg-gray-200 rounded animate-pulse"),
                    rx.el.div(class_name="h-4 w-24 bg-gray-200 rounded animate-pulse"),
                    rx.el.div(class_name="h-4 w-16 bg-gray-200 rounded animate-pulse"),
                    class_name="flex items-center justify-between py-4 border-b border-gray-100 last:border-0",
                ),
            ),
            class_name="space-y-2",
        ),
        class_name="p-6 bg-white rounded-xl border border-gray-200 shadow-sm",
    )


def loading_view() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            loading_card_skeleton(),
            loading_card_skeleton(),
            loading_card_skeleton(),
            loading_card_skeleton(),
            class_name="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8",
        ),
        loading_table_skeleton(),
        class_name="animate-fade-in",
    )