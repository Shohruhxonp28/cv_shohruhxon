from django.shortcuts import render
from django.views.generic import TemplateView
from apps.projects.models import Project
from apps.portfolio.models import Experience, SkillCategory, Achievement, Education, LearningItem
from apps.blog.models import BlogPost

class HomeView(TemplateView):
    template_name = 'core/home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Featured projects
        context['featured_projects'] = Project.objects.filter(featured=True).prefetch_related('technologies')[:3]
        
        # Recent experiences
        context['experiences'] = Experience.objects.all()[:3]
        
        # Skills grouped by category
        context['skill_categories'] = SkillCategory.objects.all().prefetch_related('skills')
        
        # Recent blog posts
        context['featured_posts'] = BlogPost.objects.filter(status='published', featured=True)[:3]
        if not context['featured_posts'].exists():
            context['featured_posts'] = BlogPost.objects.filter(status='published')[:3]
            
        # Achievements
        context['achievements'] = Achievement.objects.all()[:4]
        
        return context

class AboutView(TemplateView):
    template_name = 'core/about.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['experiences'] = Experience.objects.all()
        context['educations'] = Education.objects.all()
        context['learning_items'] = LearningItem.objects.all()
        return context

def custom_page_not_found(request, exception):
    return render(request, 'errors/404.html', status=404)
