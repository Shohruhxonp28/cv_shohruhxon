from django.contrib import admin
from django.utils.translation import gettext_lazy as _
from .models import SkillCategory, Skill, Experience, Education, LearningItem, Achievement

class SkillInline(admin.TabularInline):
    model = Skill
    extra = 1
    fields = ('name', 'icon', 'level', 'years_of_experience', 'order')

@admin.register(SkillCategory)
class SkillCategoryAdmin(admin.ModelAdmin):
    list_display = ('name_uz', 'name_en', 'name_ru', 'order')
    inlines = [SkillInline]

@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'level', 'years_of_experience', 'order')
    list_filter = ('category', 'level')
    search_fields = ('name', 'description_uz', 'description_en', 'description_ru')

@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ('company', 'position_uz', 'position_en', 'position_ru', 'start_date', 'end_date', 'is_current')
    list_filter = ('is_current', 'start_date')
    search_fields = ('company', 'position_uz', 'description_uz')
    fieldsets = (
        (_('Company Info'), {
            'fields': ('company', 'logo', 'location_uz', 'location_en', 'location_ru')
        }),
        (_('Position Details'), {
            'fields': (
                ('position_uz', 'position_en', 'position_ru'),
                ('start_date', 'end_date', 'is_current')
            )
        }),
        (_('Content'), {
            'fields': ('description_uz', 'description_en', 'description_ru')
        }),
        (_('Key Information'), {
            'fields': (
                'responsibilities_uz', 'responsibilities_en', 'responsibilities_ru',
                'achievements_uz', 'achievements_en', 'achievements_ru',
                'technologies'
            )
        }),
    )

@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ('university_uz', 'degree_uz', 'field_uz', 'start_date', 'end_date', 'is_current')
    list_filter = ('is_current', 'start_date')
    search_fields = ('university_uz', 'degree_uz')
    fieldsets = (
        (_('Institution Info'), {
            'fields': (
                ('university_uz', 'university_en', 'university_ru'),
                ('degree_uz', 'degree_en', 'degree_ru'),
                ('field_uz', 'field_en', 'field_ru')
            )
        }),
        (_('Dates'), {
            'fields': ('start_date', 'end_date', 'is_current')
        }),
        (_('Content'), {
            'fields': ('description_uz', 'description_en', 'description_ru')
        }),
    )

@admin.register(LearningItem)
class LearningItemAdmin(admin.ModelAdmin):
    list_display = ('title_uz', 'category_uz', 'date', 'order')
    list_filter = ('category_uz', 'date')
    search_fields = ('title_uz', 'description_uz')
    ordering = ('order', '-date')

@admin.register(Achievement)
class AchievementAdmin(admin.ModelAdmin):
    list_display = ('title_uz', 'organization_uz', 'date', 'order')
    search_fields = ('title_uz', 'description_uz', 'organization_uz')
    ordering = ('order', '-date')
