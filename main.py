import flet as ft

def main(page: ft.Page):
    page.title = "Inventory Overview"
    page.bgcolor = "#F5F7FB"  # Fondo grisáceo claro
    page.padding = 20
    page.theme_mode = ft.ThemeMode.LIGHT

    # --- HEADER ---
    header = ft.Row(
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        controls=[
            ft.Column([
                ft.Text("Inventory Overview", color="#7E8CA0", size=14),
                ft.Text("Main Warehouse", size=28, weight=ft.FontWeight.BOLD, color="#1A202C"),
            ], spacing=2),
            ft.Row([
                ft.IconButton(icon=ft.icons.NOTIFICATIONS_OUTLINED, icon_color="#1A202C"),
                ft.CircleAvatar(content=ft.Text("R"), bgcolor="#E2E8F0", color="#1A202C"),
            ])
        ]
    )

    # --- SEARCH BAR ---
    search_bar = ft.TextField(
        hint_text="Search products, invoices, or batch...",
        prefix_icon=ft.icons.SEARCH,
        border_radius=15,
        bgcolor=ft.colors.WHITE,
        border_color=ft.colors.TRANSPARENT,
        content_padding=15,
    )

    # --- METRIC CARDS ---
    def metric_card(title, value, subtitle, icon, color, text_color=ft.colors.WHITE):
        return ft.Container(
            content=ft.Column([
                ft.Icon(name=icon, color=text_color, size=30),
                ft.Text(value, size=32, weight=ft.FontWeight.BOLD, color=text_color),
                ft.Text(subtitle, color=text_color, size=14),
            ], spacing=5),
            bgcolor=color,
            padding=20,
            border_radius=25,
            expand=True,
            shadow=ft.BoxShadow(blur_radius=10, color=ft.colors.with_opacity(0.1, color))
        )

    metrics = ft.Row([
        metric_card("Total Stock", "1,284", "Total Stock Items", ft.icons.INVENTORY_2, "#0062CC"),
        metric_card("Low Stock", "12", "Low Stock Alerts", ft.icons.WARNING_AMBER_ROUNDED, ft.colors.WHITE, "#1A202C"),
    ], spacing=15)

    # --- QUICK ACTIONS ---
    def action_button(text, icon, icon_color):
        return ft.Container(
            content=ft.Row([
                ft.Icon(name=icon, color=icon_color, size=24),
                ft.Text(text, weight=ft.FontWeight.W_500, color="#1A202C")
            ], alignment=ft.MainAxisAlignment.CENTER),
            bgcolor=ft.colors.WHITE,
            padding=15,
            border_radius=15,
            expand=True,
        )

    quick_actions = ft.Row([
        action_button("Register Entry", ft.icons.ADD_CIRCLE, ft.colors.GREEN_400),
        action_button("Consult Stock", ft.icons.BAR_CHART, ft.colors.BLUE_400),
    ], spacing=15)

    # --- RECENT TRANSACTIONS ---
    transactions = ft.Column([
        ft.Row([
            ft.Text("RECENT TRANSACTIONS", weight=ft.FontWeight.BOLD, color="#7E8CA0"),
            ft.TextButton("SEE ALL", style=ft.ButtonStyle(color="#0062CC"))
        ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
        
        # Ejemplo de una fila de transacción
        ft.Container(
            content=ft.ListTile(
                leading=ft.Icon(ft.icons.RECEIPT_LONG, color="#7E8CA0"),
                title=ft.Text("INV-2024-001", weight="bold"),
                subtitle=ft.Text("From: Global Distributors"),
                trailing=ft.Text("+120 items", color="green", weight="bold"),
            ),
            bgcolor=ft.colors.WHITE,
            border_radius=15
        ),
    ])

    # --- NAVBAR ---
    page.navigation_bar = ft.NavigationBar(
        destinations=[
            ft.NavigationDestination(icon=ft.icons.DASHBOARD, label="Dashboard"),
            ft.NavigationDestination(icon=ft.icons.HISTORY, label="History"),
            ft.NavigationDestination(icon=ft.icons.INVENTORY, label="Stock"),
            ft.NavigationDestination(icon=ft.icons.SETTINGS, label="Settings"),
        ],
        bgcolor=ft.colors.WHITE,
    )

    # Agregar todo a la página
    page.add(
        header,
        ft.VerticalDivider(height=10, color=ft.colors.TRANSPARENT),
        search_bar,
        ft.VerticalDivider(height=10, color=ft.colors.TRANSPARENT),
        metrics,
        ft.Text("QUICK ACTIONS", weight=ft.FontWeight.BOLD, color="#7E8CA0", size=12),
        quick_actions,
        transactions
    )

ft.app(target=main)
