import reflex as rx

tailwind_config = {
    "theme": {
        "extend": {
            "colors": {
                "bg": {
                    "primary": "#001E2B",
                    "secondary": "#002B3A",
                    "tertiary": "#003548",
                },
                "accent": {
                    "primary": "#38BDF8",
                    "secondary": "#60A5FA",
                },
                "text": {
                    "primary": "#E2E8F0",
                    "secondary": "#94A3B8",
                    "muted": "#64748B",
                },
                "positive": "#4ADE80",
                "negative": "#F87171",
                "border-subtle": "#1E293B",
            },
            "fontFamily": {
                "sans": ["Inter", "system-ui", "sans-serif"],
                "mono": ["JetBrains Mono", "monospace"],
            },
        },
    },
}

config = rx.Config(
    app_name="finance_hub",
    plugins=[
        rx.plugins.SitemapPlugin(),
        rx.plugins.TailwindV4Plugin(config=tailwind_config),
    ],
)
