import os


def settings_module() -> str:
    if os.getenv("ENVIRONMENT") == "production":
        return "aurum.settings.production"
    return "aurum.settings.develop"
