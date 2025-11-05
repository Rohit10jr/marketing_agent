import posthog
from django.apps import AppConfig
from django.conf import settings

from ai_blog_bot.utils import get_ai_blog_bot_logger

logger = get_ai_blog_bot_logger(__name__)


class CoreConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "core"

    def ready(self):
        import core.signals  # noqa
        import core.webhooks  # noqa

        if settings.POSTHOG_API_KEY:
            posthog.api_key = settings.POSTHOG_API_KEY
            posthog.host = settings.POSTHOG_HOST

            if settings.ENVIRONMENT == "dev":
                posthog.debug = True
