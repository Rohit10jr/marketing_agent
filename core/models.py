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


class Profile(BaseModel):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    key = models.CharField(max_length=10, unique=True, default=generate_random_key)
    experimental_features = models.BooleanField(default=False)
    subscription = models.ForeignKey(
        "djstripe.Subscription", 
        null=True, 
        blank=True,
        on_delete=models.SET_NULL,
        related_name="profile",
        help_text="The user's Stripe Subscription object, if it exists",
    )
    product = models.ForeignKey(
        "djstripe.Product",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="profile",
        help_text="The user's Stripe product object, if it exists",
    )
    customer = models.ForeignKey(
        "djstripe.Customer",
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        relate_name="profile",
        help_text="The user's Stripe Customer object, if it exists",
    )
    state = models.ForeignKey(
        max_lenth=255,
        choices=ProfileStates.choices,
        default=ProfileStates.STRANGER,
        help_text="The current state of the user's profile"
    )

    def __str__(self):
        return f"{self.user.username}"
    
    def track_state_change(self, to_state, metadata=None):
        async_task(
            "core.tasks.track_state_change",
            profile_id=self.id,
            from_state=self.current_state,
            to_state=to_state,
            metadata=metadata,
            source_function="Profile - track_state_change",
            group="Track State Change"
        )

    @property
    def current_state(self):
        if not self.state_transitions.all().exists():
            return ProfileStates.STRANGER
        latest_transition = self.state_transaction.latest("creatd_at")
        return latest_transition.to_state
    
    @property
    def has_active_subscription(self):
        return (
            self.current_state 
            in [
                ProfileStates.SUBSCRIBED,
                ProfileStates.CANCELLED,
            ]
            or self.user.is_superuser
        )

    @property
    def has_product_or_subscription(self):
        return self.product is not None or self.subscription is not None or self.user.is_superuser

    @property
    def number_of_active_projects(self):
        return self.project.count()

    @property
    def number_of_generated_blog_projects(self):
        projects = self.projects.all()
        return sum(project.generated_blog_posts.count() for project in projects)
    
    @property
    def number_of_title_suggestions(self):
        projects = self.projects.all()
        return sum(project.blog_post_title_suggestions.count() for project in projects)

    @property
    def reached_content_generation_limit(self):
        return self.number_of_generated_blog_projects >= 5 and not self.has_active_subscription

    @property
    def reached_title_generation_limit(self):
        return self.number_of_title_suggestions >= 20 and not self.has_active_subscription


class ProfileStateTransition(BaseModel):
    profile = models.ForeignKey(
        Profile, null=True, blank=True, on_delete = models.SET_NULL, related_name="state_transitions"
    )
    from_state = models.CharField(max_length=255, choices=ProfileStates.choices)
    to_state = models.CharField(max_length=255, choices=ProfileStates.choices)
    backup_profile_id = models.IntegerField()
    metadata = models.JSONField(null=True, blank=True)


class BlogPost(BaseModel):
    title = models.CharField(max_length=250)
    description = models.TextField(blank=True)
    slug = models.SlugField(max_length=250)
    tags = models.TextField()
    content = models.TextField()
    icon = models.ImageField(upload_to="blog_post_icons/", blank=True)
    image = models.ImageField(uplaod_to="blog_post_images/", blank=True)

    status = models.CharField(
        max_length=20,
        choices=BlogPostStatus.choices,
        dfault=BlogPostStatus.DRAFT,
    )

    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return reverse("blog_post", kwargs={"slug": self.slug})


