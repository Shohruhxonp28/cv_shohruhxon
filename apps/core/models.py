from django.db import models
from django.utils.translation import get_language, gettext_lazy as _

class SingletonModel(models.Model):
    class Meta:
        abstract = True

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        pass

    @classmethod
    def load(cls):
        obj, created = cls.objects.get_or_create(pk=1)
        return obj

class SiteSettings(SingletonModel):
    site_name = models.CharField(max_length=150, default="Shohruhxon Developer")
    logo = models.ImageField(upload_to="core/logo/", blank=True, null=True)
    favicon = models.ImageField(upload_to="core/favicon/", blank=True, null=True)
    google_analytics_id = models.CharField(max_length=50, blank=True)
    
    meta_description_uz = models.TextField(verbose_name=_("Meta Description (UZ)"), blank=True)
    meta_description_en = models.TextField(verbose_name=_("Meta Description (EN)"), blank=True)
    meta_description_ru = models.TextField(verbose_name=_("Meta Description (RU)"), blank=True)

    class Meta:
        verbose_name = _("Site Settings")
        verbose_name_plural = _("Site Settings")

    def __str__(self):
        return self.site_name

    @property
    def meta_description(self):
        lang = get_language()
        return getattr(self, f'meta_description_{lang}', self.meta_description_uz) or self.meta_description_uz

class Profile(SingletonModel):
    SYSTEM_STATUS_CHOICES = (
        ('ONLINE', 'ONLINE'),
        ('OFFLINE', 'OFFLINE'),
        ('BUSY', 'BUSY'),
        ('AWAY', 'AWAY'),
    )

    name = models.CharField(max_length=100, default="Shohruhxon")
    profile_image = models.ImageField(upload_to="core/profile/", blank=True, null=True)
    location = models.CharField(max_length=150, default="Tashkent, Uzbekistan")
    email = models.EmailField(default="shohruhxon@example.com")
    phone = models.CharField(max_length=50, blank=True)
    
    # Multilingual Title & Headline
    professional_title_uz = models.CharField(max_length=150, verbose_name=_("Title (UZ)"), default="Python / Django Developer")
    professional_title_en = models.CharField(max_length=150, verbose_name=_("Title (EN)"), default="Python / Django Developer")
    professional_title_ru = models.CharField(max_length=150, verbose_name=_("Title (RU)"), default="Python / Django Developer")
    
    resume_headline_uz = models.CharField(max_length=200, verbose_name=_("Resume Headline (UZ)"), blank=True)
    resume_headline_en = models.CharField(max_length=200, verbose_name=_("Resume Headline (EN)"), blank=True)
    resume_headline_ru = models.CharField(max_length=200, verbose_name=_("Resume Headline (RU)"), blank=True)

    # Bios
    short_bio_uz = models.TextField(verbose_name=_("Short Bio (UZ)"), blank=True)
    short_bio_en = models.TextField(verbose_name=_("Short Bio (EN)"), blank=True)
    short_bio_ru = models.TextField(verbose_name=_("Short Bio (RU)"), blank=True)

    full_biography_uz = models.TextField(verbose_name=_("Full Biography (UZ)"), blank=True)
    full_biography_en = models.TextField(verbose_name=_("Full Biography (EN)"), blank=True)
    full_biography_ru = models.TextField(verbose_name=_("Full Biography (RU)"), blank=True)

    # Availability
    availability_uz = models.CharField(max_length=150, verbose_name=_("Availability (UZ)"), default="Yangi loyihalar uchun ochiq")
    availability_en = models.CharField(max_length=150, verbose_name=_("Availability (EN)"), default="Available for opportunities")
    availability_ru = models.CharField(max_length=150, verbose_name=_("Availability (RU)"), default="Доступен для предложений")

    developer_status_uz = models.CharField(max_length=100, verbose_name=_("Developer Status (UZ)"), default="Faol")
    developer_status_en = models.CharField(max_length=100, verbose_name=_("Developer Status (EN)"), default="Active")
    developer_status_ru = models.CharField(max_length=100, verbose_name=_("Developer Status (RU)"), default="Активен")

    # Dynamic status details
    system_status = models.CharField(max_length=15, choices=SYSTEM_STATUS_CHOICES, default='ONLINE')
    
    currently_building_uz = models.CharField(max_length=150, verbose_name=_("Currently Building (UZ)"), default="Django-based products")
    currently_building_en = models.CharField(max_length=150, verbose_name=_("Currently Building (EN)"), default="Django-based products")
    currently_building_ru = models.CharField(max_length=150, verbose_name=_("Currently Building (RU)"), default="Django-based products")

    focus_uz = models.CharField(max_length=150, verbose_name=_("Focus (UZ)"), default="Backend / APIs / Product Development")
    focus_en = models.CharField(max_length=150, verbose_name=_("Focus (EN)"), default="Backend / APIs / Product Development")
    focus_ru = models.CharField(max_length=150, verbose_name=_("Focus (RU)"), default="Backend / APIs / Product Development")

    stack_uz = models.CharField(max_length=150, verbose_name=_("Stack (UZ)"), default="Python × Django × PostgreSQL")
    stack_en = models.CharField(max_length=150, verbose_name=_("Stack (EN)"), default="Python × Django × PostgreSQL")
    stack_ru = models.CharField(max_length=150, verbose_name=_("Stack (RU)"), default="Python × Django × PostgreSQL")

    # Coordinates
    github = models.URLField(blank=True)
    telegram = models.URLField(blank=True)
    linkedin = models.URLField(blank=True)
    website = models.URLField(blank=True)

    # SEO metadata
    seo_title_uz = models.CharField(max_length=150, verbose_name=_("SEO Title (UZ)"), blank=True)
    seo_title_en = models.CharField(max_length=150, verbose_name=_("SEO Title (EN)"), blank=True)
    seo_title_ru = models.CharField(max_length=150, verbose_name=_("SEO Title (RU)"), blank=True)

    seo_description_uz = models.CharField(max_length=255, verbose_name=_("SEO Description (UZ)"), blank=True)
    seo_description_en = models.CharField(max_length=255, verbose_name=_("SEO Description (EN)"), blank=True)
    seo_description_ru = models.CharField(max_length=255, verbose_name=_("SEO Description (RU)"), blank=True)

    class Meta:
        verbose_name = _("Profile")
        verbose_name_plural = _("Profile")

    def __str__(self):
        return self.name

    @property
    def professional_title(self):
        lang = get_language()
        return getattr(self, f'professional_title_{lang}', self.professional_title_uz) or self.professional_title_uz

    @property
    def resume_headline(self):
        lang = get_language()
        return getattr(self, f'resume_headline_{lang}', self.resume_headline_uz) or self.resume_headline_uz

    @property
    def short_bio(self):
        lang = get_language()
        return getattr(self, f'short_bio_{lang}', self.short_bio_uz) or self.short_bio_uz

    @property
    def full_biography(self):
        lang = get_language()
        return getattr(self, f'full_biography_{lang}', self.full_biography_uz) or self.full_biography_uz

    @property
    def availability(self):
        lang = get_language()
        return getattr(self, f'availability_{lang}', self.availability_uz) or self.availability_uz

    @property
    def developer_status(self):
        lang = get_language()
        return getattr(self, f'developer_status_{lang}', self.developer_status_uz) or self.developer_status_uz

    @property
    def currently_building(self):
        lang = get_language()
        return getattr(self, f'currently_building_{lang}', self.currently_building_uz) or self.currently_building_uz

    @property
    def focus(self):
        lang = get_language()
        return getattr(self, f'focus_{lang}', self.focus_uz) or self.focus_uz

    @property
    def stack(self):
        lang = get_language()
        return getattr(self, f'stack_{lang}', self.stack_uz) or self.stack_uz

    @property
    def seo_title(self):
        lang = get_language()
        val = getattr(self, f'seo_title_{lang}', self.seo_title_uz)
        return val if val else self.name

    @property
    def seo_description(self):
        lang = get_language()
        val = getattr(self, f'seo_description_{lang}', self.seo_description_uz)
        return val if val else self.short_bio

class SocialLink(models.Model):
    name = models.CharField(max_length=50)
    url = models.URLField()
    icon = models.CharField(max_length=100, help_text="e.g. 'fab fa-github'")
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order']
        verbose_name = _("Social Link")
        verbose_name_plural = _("Social Links")

    def __str__(self):
        return self.name

class Translation(models.Model):
    key = models.CharField(max_length=150, unique=True, help_text="e.g. 'Home'")
    text_uz = models.TextField(verbose_name=_("Translation (UZ)"))
    text_en = models.TextField(verbose_name=_("Translation (EN)"))
    text_ru = models.TextField(verbose_name=_("Translation (RU)"))

    class Meta:
        ordering = ['key']
        verbose_name = _("UI Translation")
        verbose_name_plural = _("UI Translations")

    def __str__(self):
        return self.key

    @property
    def text(self):
        lang = get_language()
        return getattr(self, f'text_{lang}', self.text_uz) or self.text_uz
