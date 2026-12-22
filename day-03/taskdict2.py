default_settings = {
    "theme": "light",
    "language": "en",
    "notifications": True,
    "font_size": 14,
}

user_settings = {
    "theme": "dark",
    "font_size": 16,
}

merged = {**default_settings, **user_settings}

print(merged)
# {'theme': 'dark', 'language': 'en', 'notifications': True, 'font_size': 16}