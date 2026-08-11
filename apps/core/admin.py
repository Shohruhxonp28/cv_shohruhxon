from django.contrib import admin
from django.urls import reverse
from django.shortcuts import redirect
from django.utils.translation import gettext_lazy as _
from .models import SiteSettings, Profile, SocialLink, Translation

@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    fieldsets = (
        (_('General'), {
            'fields': ('site_name', 'logo', 'favicon')
        }),
        (_('Meta & Analytics'), {
            'fields': ('meta_description_uz', 'meta_description_en', 'meta_description_ru', 'google_analytics_id')
        }),
    )

    def has_add_permission(self, request):
        return not SiteSettings.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False

    def changelist_view(self, request, extra_context=None):
        obj = SiteSettings.load()
        return redirect(reverse('admin:core_sitesettings_change', args=[obj.pk]))

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    fieldsets = (
        (_('Basic Info'), {
            'fields': ('name', 'profile_image', 'location', 'email', 'phone')
        }),
        (_('Titles & Headline'), {
            'fields': (
                ('professional_title_uz', 'professional_title_en', 'professional_title_ru'),
                ('resume_headline_uz', 'resume_headline_en', 'resume_headline_ru')
            )
        }),
        (_('Developer Details (Statuses)'), {
            'fields': (
                'system_status',
                ('currently_building_uz', 'currently_building_en', 'currently_building_ru'),
                ('focus_uz', 'focus_en', 'focus_ru'),
                ('stack_uz', 'stack_en', 'stack_ru'),
                ('availability_uz', 'availability_en', 'availability_ru'),
                ('developer_status_uz', 'developer_status_en', 'developer_status_ru')
            )
        }),
        (_('Biographies'), {
            'fields': (
                'short_bio_uz', 'short_bio_en', 'short_bio_ru',
                'full_biography_uz', 'full_biography_en', 'full_biography_ru'
            )
        }),
        (_('Social Links'), {
            'fields': ('github', 'telegram', 'linkedin', 'website')
        }),
        (_('SEO Metadata'), {
            'fields': (
                ('seo_title_uz', 'seo_title_en', 'seo_title_ru'),
                ('seo_description_uz', 'seo_description_en', 'seo_description_ru')
            ),
            'classes': ('collapse',),
        }),
    )

    def has_add_permission(self, request):
        return not Profile.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False

    def changelist_view(self, request, extra_context=None):
        obj = Profile.load()
        return redirect(reverse('admin:core_profile_change', args=[obj.pk]))

@admin.register(SocialLink)
class SocialLinkAdmin(admin.ModelAdmin):
    list_display = ('name', 'url', 'order', 'is_active')
    list_editable = ('order', 'is_active')
    ordering = ('order',)

@admin.register(Translation)
class TranslationAdmin(admin.ModelAdmin):
    list_display = ('key', 'text_uz', 'text_en', 'text_ru')
    search_fields = ('key', 'text_uz', 'text_en', 'text_ru')
