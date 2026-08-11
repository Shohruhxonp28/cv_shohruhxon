from django.contrib.sitemaps import Sitemap
from django.urls import reverse
from apps.projects.models import Project
from apps.blog.models import BlogPost

class StaticViewSitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.8

    def items(self):
        return [
            'core:home',
            'core:about',
            'portfolio:experience_list',
            'portfolio:skill_list',
            'portfolio:education_list',
            'portfolio:achievement_list',
            'projects:project_list',
            'blog:post_list',
            'cv:cv_detail',
            'contact:contact',
        ]

    def location(self, item):
        return reverse(item)

class ProjectSitemap(Sitemap):
    changefreq = "monthly"
    priority = 0.9

    def items(self):
        return Project.objects.all()

class BlogPostSitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.7

    def items(self):
        return BlogPost.objects.filter(status='published')

    def lastmod(self, obj):
        return obj.pub_date or obj.created_at
