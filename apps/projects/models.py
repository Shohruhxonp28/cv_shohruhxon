from django.db import models
from django.urls import reverse
from django.utils.translation import get_language, gettext_lazy as _

class Project(models.Model):
    title = models.CharField(max_length=150)
    slug = models.SlugField(max_length=150, unique=True)
    cover_image = models.ImageField(upload_to="projects/covers/")
    
    # URL references
    github_url = models.URLField(blank=True)
    live_demo_url = models.URLField(blank=True)
    
    # Flags & Ordering
    featured = models.BooleanField(default=False)
    order = models.IntegerField(default=0)
    start_date = models.DateField()
    end_date = models.DateField(blank=True, null=True, help_text="Leave blank if active")

    # Multilingual Short / Full Descriptions
    short_description_uz = models.TextField(verbose_name=_("Short Description (UZ)"))
    short_description_en = models.TextField(verbose_name=_("Short Description (EN)"))
    short_description_ru = models.TextField(verbose_name=_("Short Description (RU)"))

    full_description_uz = models.TextField(verbose_name=_("Full Description (UZ)"), blank=True)
    full_description_en = models.TextField(verbose_name=_("Full Description (EN)"), blank=True)
    full_description_ru = models.TextField(verbose_name=_("Full Description (RU)"), blank=True)

    # Project metadata / case study details
    status_uz = models.CharField(max_length=100, verbose_name=_("Status (UZ)"), default="Yakunlangan")
    status_en = models.CharField(max_length=100, verbose_name=_("Status (EN)"), default="Completed")
    status_ru = models.CharField(max_length=100, verbose_name=_("Status (RU)"), default="Завершен")

    role_uz = models.CharField(max_length=150, verbose_name=_("My Role (UZ)"), default="Lead Backend Dasturchi")
    role_en = models.CharField(max_length=150, verbose_name=_("My Role (EN)"), default="Lead Backend Developer")
    role_ru = models.CharField(max_length=150, verbose_name=_("My Role (RU)"), default="Ведущий разработчик")

    # Case study structure fields
    problem_uz = models.TextField(verbose_name=_("The Problem (UZ)"), blank=True)
    problem_en = models.TextField(verbose_name=_("The Problem (EN)"), blank=True)
    problem_ru = models.TextField(verbose_name=_("The Problem (RU)"), blank=True)

    solution_uz = models.TextField(verbose_name=_("The Solution (UZ)"), blank=True)
    solution_en = models.TextField(verbose_name=_("The Solution (EN)"), blank=True)
    solution_ru = models.TextField(verbose_name=_("The Solution (RU)"), blank=True)

    challenges_uz = models.TextField(verbose_name=_("Key Challenges (UZ)"), blank=True)
    challenges_en = models.TextField(verbose_name=_("Key Challenges (EN)"), blank=True)
    challenges_ru = models.TextField(verbose_name=_("Key Challenges (RU)"), blank=True)

    results_uz = models.TextField(verbose_name=_("Results & Metrics (UZ)"), blank=True)
    results_en = models.TextField(verbose_name=_("Results & Metrics (EN)"), blank=True)
    results_ru = models.TextField(verbose_name=_("Results & Metrics (RU)"), blank=True)

    class Meta:
        ordering = ['order', '-start_date']
        verbose_name = _("Project")
        verbose_name_plural = _("Projects")

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('projects:project_detail', kwargs={'slug': self.slug})

    @property
    def short_description(self):
        lang = get_language()
        return getattr(self, f'short_description_{lang}', self.short_description_uz) or self.short_description_uz

    @property
    def full_description(self):
        lang = get_language()
        return getattr(self, f'full_description_{lang}', self.full_description_uz) or self.full_description_uz

    @property
    def status(self):
        lang = get_language()
        return getattr(self, f'status_{lang}', self.status_uz) or self.status_uz

    @property
    def role(self):
        lang = get_language()
        return getattr(self, f'role_{lang}', self.role_uz) or self.role_uz

    @property
    def problem(self):
        lang = get_language()
        return getattr(self, f'problem_{lang}', self.problem_uz) or self.problem_uz

    @property
    def solution(self):
        lang = get_language()
        return getattr(self, f'solution_{lang}', self.solution_uz) or self.solution_uz

    @property
    def challenges(self):
        lang = get_language()
        return getattr(self, f'challenges_{lang}', self.challenges_uz) or self.challenges_uz

    @property
    def results(self):
        lang = get_language()
        return getattr(self, f'results_{lang}', self.results_uz) or self.results_uz

class ProjectImage(models.Model):
    project = models.ForeignKey(Project, related_name='images', on_delete=models.CASCADE)
    image = models.ImageField(upload_to="projects/gallery/")
    
    caption_uz = models.CharField(max_length=200, verbose_name=_("Caption (UZ)"), blank=True)
    caption_en = models.CharField(max_length=200, verbose_name=_("Caption (EN)"), blank=True)
    caption_ru = models.CharField(max_length=200, verbose_name=_("Caption (RU)"), blank=True)
    
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']
        verbose_name = _("Project Image")
        verbose_name_plural = _("Project Images")

    def __str__(self):
        return f"Gallery image for {self.project.title}"

    @property
    def caption(self):
        lang = get_language()
        return getattr(self, f'caption_{lang}', self.caption_uz) or self.caption_uz

class ProjectTechnology(models.Model):
    project = models.ForeignKey(Project, related_name='technologies', on_delete=models.CASCADE)
    name = models.CharField(max_length=50)
    icon = models.CharField(max_length=50, blank=True, help_text="e.g. 'devicon-django-plain' or 'fab fa-css3'")

    class Meta:
        verbose_name = _("Project Technology")
        verbose_name_plural = _("Project Technologies")

    def __str__(self):
        return f"{self.name} ({self.project.title})"
