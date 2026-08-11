from django.contrib import admin
from django.urls import reverse
from django.shortcuts import redirect
from django.utils.translation import gettext_lazy as _
from .models import CVSettings

@admin.register(CVSettings)
class CVSettingsAdmin(admin.ModelAdmin):
    filter_horizontal = ('selected_projects', 'selected_experiences', 'selected_skills', 'selected_education', 'selected_achievements')
    
    fieldsets = (
        (_('Template Config'), {
            'fields': ('cv_template',)
        }),
        (_('Contact Info Overrides'), {
            'fields': ('contact_email', 'contact_phone', 'contact_telegram', 'contact_linkedin', 'contact_github')
        }),
        (_('Professional Summaries'), {
            'fields': ('summary_uz', 'summary_en', 'summary_ru')
        }),
        (_('Languages Competencies'), {
            'fields': ('languages_uz', 'languages_en', 'languages_ru')
        }),
        (_('CV Items Selection'), {
            'fields': ('selected_experiences', 'selected_projects', 'selected_skills', 'selected_education', 'selected_achievements'),
            'description': _("Select and filter which items appear on the A4 CV page.")
        }),
    )

    def has_add_permission(self, request):
        return not CVSettings.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False

    def changelist_view(self, request, extra_context=None):
        obj = CVSettings.load()
        return redirect(reverse('admin:cv_cvsettings_change', args=[obj.pk]))
