from django.db import models
from django.utils.translation import get_language, gettext_lazy as _
from apps.core.models import SingletonModel
from apps.projects.models import Project
from apps.portfolio.models import Experience, Skill, Education, Achievement

class CVSettings(SingletonModel):
    TEMPLATE_CHOICES = (
        ('minimal', 'Minimal'),
        ('modern', 'Modern'),
        ('developer', 'Developer'),
    )

    cv_template = models.CharField(max_length=20, choices=TEMPLATE_CHOICES, default='minimal')
    
    # Custom M2M fields to select which elements to display on CV
    selected_projects = models.ManyToManyField(Project, blank=True, verbose_name=_("Show Projects on CV"))
    selected_experiences = models.ManyToManyField(Experience, blank=True, verbose_name=_("Show Experiences on CV"))
    selected_skills = models.ManyToManyField(Skill, blank=True, verbose_name=_("Show Skills on CV"))
    selected_education = models.ManyToManyField(Education, blank=True, verbose_name=_("Show Education on CV"))
    selected_achievements = models.ManyToManyField(Achievement, blank=True, verbose_name=_("Show Achievements on CV"))

    # CV specific summary overrides
    summary_uz = models.TextField(verbose_name=_("Professional Summary (UZ)"), blank=True)
    summary_en = models.TextField(verbose_name=_("Professional Summary (EN)"), blank=True)
    summary_ru = models.TextField(verbose_name=_("Professional Summary (RU)"), blank=True)

    languages_uz = models.CharField(max_length=255, verbose_name=_("Languages Competencies (UZ)"), default="O'zbekcha (Ona tili), Inglizcha (B2), Ruscha (Muloqot)")
    languages_en = models.CharField(max_length=255, verbose_name=_("Languages Competencies (EN)"), default="Uzbek (Native), English (B2), Russian (Conversational)")
    languages_ru = models.CharField(max_length=255, verbose_name=_("Languages Competencies (RU)"), default="Узбекский (Родной), Английский (B2), Русский (Разговорный)")

    # Contact Info Overrides
    contact_email = models.EmailField(default="shohruhxon@example.com")
    contact_phone = models.CharField(max_length=50, default="+998 90 123 45 67")
    contact_telegram = models.CharField(max_length=100, default="@shohruhxon_dev")
    contact_linkedin = models.URLField(blank=True, default="https://linkedin.com")
    contact_github = models.URLField(blank=True, default="https://github.com")

    class Meta:
        verbose_name = _("CV Settings")
        verbose_name_plural = _("CV Settings")

    def __str__(self):
        return f"CV Settings ({self.get_cv_template_display()})"

    @property
    def summary(self):
        lang = get_language()
        return getattr(self, f'summary_{lang}', self.summary_uz) or self.summary_uz

    @property
    def languages(self):
        lang = get_language()
        return getattr(self, f'languages_{lang}', self.languages_uz) or self.languages_uz
