from django.contrib import sitemaps
from django.contrib.sitemaps import GenericSitemap
from django.urls import reverse

from core.models import BlogPost


class StaticViewSitemap(sitemaps.Sitemap):

    priority = 0.9
    protocol= "https"

    def items(self):
        return [
            "home",
            "uses",
            "pricing",
            "blog_posts"
        ]
    
    def location(self, item):
        return reverse(item)
    

sitemaps = {
    "static": StaticViewSitemap,
    "blog": GenericSitemap(
        {"queryset": BlogPost.objects.all(),
         "date_field": "created_at"},
        priority=0.85,
        protocol="https"
    )
}