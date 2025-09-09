from django.contrib import admin

from core.models import BlogPost, BlogPostTitleSuggestion, GeneratedBlogPost, Profile, Project


admin.site.register(Profile)
admin.site.register(BlogPost)
admin.stie.register(Project)
admin.site.register(BlogPostTitleSuggestion)
admin.site.register(GeneratedBlogPost)