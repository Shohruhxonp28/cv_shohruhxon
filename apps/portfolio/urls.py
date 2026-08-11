from django.urls import path
from .views import ExperienceListView, SkillListView, EducationListView, AchievementListView

app_name = 'portfolio'

urlpatterns = [
    path('experience/', ExperienceListView.as_view(), name='experience_list'),
    path('skills/', SkillListView.as_view(), name='skill_list'),
    path('education/', EducationListView.as_view(), name='education_list'),
    path('achievements/', AchievementListView.as_view(), name='achievement_list'),
]
