from django.views.generic import ListView
from .models import Experience, SkillCategory, Education, LearningItem, Achievement

class ExperienceListView(ListView):
    model = Experience
    template_name = 'portfolio/experience_list.html'
    context_object_name = 'experiences'

class SkillListView(ListView):
    model = SkillCategory
    template_name = 'portfolio/skill_list.html'
    context_object_name = 'categories'

    def get_queryset(self):
        return SkillCategory.objects.all().prefetch_related('skills')

class EducationListView(ListView):
    model = Education
    template_name = 'portfolio/education_list.html'
    context_object_name = 'educations'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['learning_items'] = LearningItem.objects.all()
        return context

class AchievementListView(ListView):
    model = Achievement
    template_name = 'portfolio/achievement_list.html'
    context_object_name = 'achievements'
