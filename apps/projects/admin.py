from django.contrib import admin
from django.utils.translation import gettext_lazy as _
from .models import Project, ProjectImage, ProjectTechnology

class ProjectImageInline(admin.TabularInline):
    model = ProjectImage
    extra = 1
    fields = ('image', 'caption_uz', 'caption_en', 'caption_ru', 'order')

class ProjectTechnologyInline(admin.TabularInline):
    model = ProjectTechnology
    extra = 1
    fields = ('name', 'icon')

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'status_uz', 'featured', 'order', 'start_date', 'end_date')
    list_editable = ('featured', 'order')
    list_filter = ('featured', 'start_date')
    search_fields = ('title', 'short_description_uz', 'short_description_en')
    prepopulated_fields = {'slug': ('title',)}
    inlines = [ProjectImageInline, ProjectTechnologyInline]
    fieldsets = (
        (_('General Info'), {
            'fields': ('title', 'slug', 'cover_image', 'start_date', 'end_date', 'featured', 'order')
        }),
        (_('Links'), {
            'fields': ('github_url', 'live_demo_url')
        }),
        (_('Short Descriptions'), {
            'fields': ('short_description_uz', 'short_description_en', 'short_description_ru')
        }),
        (_('Full Descriptions'), {
            'fields': ('full_description_uz', 'full_description_en', 'full_description_ru')
        }),
        (_('Metadata'), {
            'fields': (
                ('status_uz', 'status_en', 'status_ru'),
                ('role_uz', 'role_en', 'role_ru')
            )
        }),
        (_('Case Study Details'), {
            'fields': (
                'problem_uz', 'problem_en', 'problem_ru',
                'solution_uz', 'solution_en', 'solution_ru',
                'challenges_uz', 'challenges_en', 'challenges_ru',
                'results_uz', 'results_en', 'results_ru'
            )
        }),
    )
admin.site.register(ProjectImage)
admin.site.register(ProjectTechnology)
