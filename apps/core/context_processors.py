from django.utils.translation import get_language
from datetime import date
from django.db.models import Min
from .models import SiteSettings, Profile, SocialLink, Translation
from apps.portfolio.models import Experience, Skill
from apps.projects.models import Project
from apps.blog.models import BlogPost

def site_context(request):
    lang = get_language()
    
    # 1. UI Translations
    ui_translations = {}
    for item in Translation.objects.all():
        val = getattr(item, f'text_{lang}', item.text_uz) or item.text_uz
        ui_translations[item.key] = val

    # 2. Dynamic Statistics
    # Years of experience
    earliest = Experience.objects.aggregate(Min('start_date'))['start_date__min']
    if earliest:
        years_exp = date.today().year - earliest.year
        if years_exp < 1:
            years_exp = 1
    else:
        years_exp = 0

    projects_count = Project.objects.count()
    articles_count = BlogPost.objects.filter(status='published').count()
    skills_count = Skill.objects.count()

    stats = {
        'years_experience': years_exp,
        'projects_completed': projects_count,
        'articles_count': articles_count,
        'skills_count': skills_count,
    }
        
    return {
        'site_settings': SiteSettings.load(),
        'profile': Profile.load(),
        'social_links': SocialLink.objects.filter(is_active=True),
        'ui': ui_translations,
        'stats': stats,
    }
