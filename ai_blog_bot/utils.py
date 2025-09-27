import structlog


def get_ai_blog_bot_logger(name):
    """This will add a `ai_blog_bot` prefix to logger for easy configuration."""

    return structlog.get_logger(
        f"ai_blog_bot.{name}",
        project="ai_blog_bot",
    )
