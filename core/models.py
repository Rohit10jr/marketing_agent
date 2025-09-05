from decimal import Decimal, InvalidOperation

import requests
from django.conf import settings 
from django.contrib.auth.models import User
from django.db import models, transaction
from django.urls import reverse
from django.utils import timezone 
from django_q.tasks import async_task 
from pydantic_ai import Agent, RunContext
from pydantic_ai.models.openai import OpenAIModel
from pydantic_ai.models.openai import OpenAIChatModel
from pydantic_ai.providers.openai import OpenAIProvider

from core.base_models import BaseModel
from core.choices import (
    BlogPostStatus,
    Category,
    ContentType,
    KeywordDataSource,
    Language,
    ProfileStates,
    ProjectPageType,
    ProjectStyle,
    ProjectType,
)
from core.model_utils import (
    generate_random_key,
    get_html_content,
    get_markdown_content,
    run_agent_synchronously,
)
from core.prompts import (
    GENERATE_CONTENT_SYSTEM_PROMPTS,
    TITLE_SUGGESTION_SYSTEM_PROMPTS
)
from core.schemas import (
    BlogPostContent,
    BlogPostGenerationContext,
    CompetitorAnalysis,
    CompetitorAnalysisContext,
    CompetitorDetails,
    ProjectDetails,
    ProjectPageContext,
    ProjectPageDetails,
    TitleSuggestion,
    TitleSuggestionContext,
    TitleSuggestions,
    WebPageContent,
)
from ai_blog_bot.utils import get_seo_blog_bot_logger

logger = get_seo_blog_bot_logger(__name__)


