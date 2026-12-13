JAZZMIN_SETTINGS = {
    # Sahifa va sarlavhalar
    "site_title": "TodoRest Admin",
    "site_header": "TodoRest",
    "site_brand": "TodoRest Panel",
    "welcome_sign": "TodoRest boshqaruv paneliga xush kelibsiz",
    "copyright": "TodoRest 2026",

    # Yuqori qidiruv paneli (qidirish maydoni yaqqol ko'rinadi)
    "search_model": ["accounts.CustomUser", "products.Product", "products.Order"],

    # Foydalanuvchi avatari (CustomUser.avatar maydonidan oladi)
    "user_avatar": "avatar",

    # Yuqori menyu tugmalari
    "topmenu_links": [
        {"name": "Bosh sahifa", "url": "admin:index", "permissions": ["auth.view_user"]},
        {"model": "products.Order"},
        {"model": "products.Product"},
        {"app": "accounts"},
    ],

    # Chap yon menyu sozlamalari
    "show_sidebar": True,
    "navigation_expanded": True,
    "hide_apps": [],
    "hide_models": [],

    # Ilova va modellar tartibi
    "order_with_respect_to": [
        "accounts",
        "products",
        "products.Order",
        "products.OrderItem",
        "products.Product",
        "products.Article",
    ],

    # Har bir app va model uchun aniq ikonka (FontAwesome)
    "icons": {
        "auth": "fas fa-users-cog",
        "auth.Group": "fas fa-user-shield",
        "accounts": "fas fa-user-circle",
        "accounts.CustomUser": "fas fa-user",
        "products": "fas fa-shopping-bag",
        "products.Product": "fas fa-box-open",
        "products.Order": "fas fa-shopping-cart",
        "products.OrderItem": "fas fa-list-ol",
        "products.Article": "fas fa-newspaper",
        "base": "fas fa-layer-group",
    },
    "default_icon_parents": "fas fa-folder",
    "default_icon_children": "fas fa-circle",

    # Forma va tugmalarni qulay joylashtirish
    "changeform_format": "horizontal_tabs",
    "changeform_format_overrides": {
        "accounts.CustomUser": "collapsible",
        "products.Order": "single",
    },

    # UI Builder ni o'chirish (tayyor chiroyli dizayn saqlanishi uchun)
    "show_ui_builder": False,

    # Maxsus CSS faylni ulash (input, tugma va hover effektlar yanada aniq ko'rinishi uchun)
    "custom_css": "css/custom.css",
}


JAZZMIN_UI_TWEAKS = {
    "navbar_small_text": False,
    "footer_small_text": False,
    "body_small_text": False,
    "brand_small_text": False,
    "brand_colour": "navbar-dark",
    "accent": "accent-primary",
    "navbar": "navbar-dark navbar-primary",
    "no_navbar_border": False,
    "navbar_fixed": True,
    "layout_boxed": False,
    "footer_fixed": False,
    "sidebar_fixed": True,
    "sidebar": "sidebar-dark-primary",
    "sidebar_nav_small_text": False,
    "sidebar_disable_expand": False,
    "sidebar_nav_child_indent": True,
    "sidebar_nav_compact_style": False,
    "sidebar_nav_legacy_style": False,
    "sidebar_nav_flat_style": False,
    "theme": "flatly",  # Toza, yorqin va kontrastli tema
    "dark_mode_theme": "darkly",
    "button_classes": {
        "primary": "btn-primary",
        "secondary": "btn-outline-secondary",
        "info": "btn-info",
        "warning": "btn-warning",
        "danger": "btn-danger",
        "success": "btn-success",
    },
}