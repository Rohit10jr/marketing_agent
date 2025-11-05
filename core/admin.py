from django.contrib import admin

from core.models import (
    AutoSubmissionSetting,
    BlogPost,
    BlogPostTitleSuggestion,
    GeneratedBlogPost,
    Profile,
    Project,
    ProfileStateTransition
)
from django.contrib.auth.models import User
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin


admin.site.register(Profile)
admin.site.register(BlogPost)
admin.site.register(Project)
admin.site.register(GeneratedBlogPost)
admin.site.register(AutoSubmissionSetting)
admin.site.register(ProfileStateTransition)
admin.site.register(BlogPostTitleSuggestion)

admin.site.unregister(User)

@admin.register(User)
class CustomUserAdmin(BaseUserAdmin):
    list_display = ('id', 'username', 'email', 'first_name', 'last_name', 'is_staff')
    readonly_fields = ('id',)