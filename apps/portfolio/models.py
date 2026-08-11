from django.db import models
from django.utils.translation import get_language, gettext_lazy as _

class SkillCategory(models.Model):
    name_uz = models.CharField(max_length=100, verbose_name=_("Category Name (UZ)"))
    name_en = models.CharField(max_length=100, verbose_name=_("Category Name (EN)"))
    name_ru = models.CharField(max_length=100, verbose_name=_("Category Name (RU)"))
    icon = models.CharField(max_length=50, blank=True, help_text="FontAwesome icon class, e.g. 'fas fa-code'")
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']
        verbose_name = _("Skill Category")
        verbose_name_plural = _("Skill Categories")

    def __str__(self):
        return self.name

    @property
    def name(self):
        lang = get_language()
        return getattr(self, f'name_{lang}', self.name_uz) or self.name_uz

class Skill(models.Model):
    category = models.ForeignKey(SkillCategory, related_name='skills', on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    icon = models.CharField(max_length=50, blank=True, help_text="e.g. 'devicon-django-plain'")
    level = models.IntegerField(default=3, choices=[(i, str(i)) for i in range(1, 6)], help_text="Level between 1 and 5")
    years_of_experience = models.IntegerField(default=1)
    
    description_uz = models.TextField(verbose_name=_("Description (UZ)"), blank=True)
    description_en = models.TextField(verbose_name=_("Description (EN)"), blank=True)
    description_ru = models.TextField(verbose_name=_("Description (RU)"), blank=True)
    
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['category__order', 'order']
        verbose_name = _("Skill")
        verbose_name_plural = _("Skills")

    def __str__(self):
        return f"{self.name} ({self.category.name})"

    @property
    def description(self):
        lang = get_language()
        return getattr(self, f'description_{lang}', self.description_uz) or self.description_uz

class Experience(models.Model):
    company = models.CharField(max_length=150)
    logo = models.ImageField(upload_to="portfolio/experience/", blank=True, null=True)
    
    position_uz = models.CharField(max_length=150, verbose_name=_("Position (UZ)"))
    position_en = models.CharField(max_length=150, verbose_name=_("Position (EN)"))
    position_ru = models.CharField(max_length=150, verbose_name=_("Position (RU)"))
    
    location_uz = models.CharField(max_length=150, verbose_name=_("Location (UZ)"), blank=True)
    location_en = models.CharField(max_length=150, verbose_name=_("Location (EN)"), blank=True)
    location_ru = models.CharField(max_length=150, verbose_name=_("Location (RU)"), blank=True)

    start_date = models.DateField()
    end_date = models.DateField(blank=True, null=True, help_text="Leave blank if current job")
    is_current = models.BooleanField(default=False)

    description_uz = models.TextField(verbose_name=_("Description (UZ)"), blank=True)
    description_en = models.TextField(verbose_name=_("Description (EN)"), blank=True)
    description_ru = models.TextField(verbose_name=_("Description (RU)"), blank=True)

    responsibilities_uz = models.TextField(verbose_name=_("Responsibilities (UZ)"), blank=True)
    responsibilities_en = models.TextField(verbose_name=_("Responsibilities (EN)"), blank=True)
    responsibilities_ru = models.TextField(verbose_name=_("Responsibilities (RU)"), blank=True)

    achievements_uz = models.TextField(verbose_name=_("Achievements (UZ)"), blank=True)
    achievements_en = models.TextField(verbose_name=_("Achievements (EN)"), blank=True)
    achievements_ru = models.TextField(verbose_name=_("Achievements (RU)"), blank=True)

    technologies = models.CharField(max_length=255, help_text="Comma-separated list, e.g. Django, DRF, Celery, Redis", blank=True)

    class Meta:
        ordering = ['-start_date']
        verbose_name = _("Experience")
        verbose_name_plural = _("Experiences")

    def __str__(self):
        return f"{self.position} at {self.company}"

    @property
    def position(self):
        lang = get_language()
        return getattr(self, f'position_{lang}', self.position_uz) or self.position_uz

    @property
    def location(self):
        lang = get_language()
        return getattr(self, f'location_{lang}', self.location_uz) or self.location_uz

    @property
    def description(self):
        lang = get_language()
        return getattr(self, f'description_{lang}', self.description_uz) or self.description_uz

    @property
    def responsibilities(self):
        lang = get_language()
        return getattr(self, f'responsibilities_{lang}', self.responsibilities_uz) or self.responsibilities_uz

    @property
    def achievements(self):
        lang = get_language()
        return getattr(self, f'achievements_{lang}', self.achievements_uz) or self.achievements_uz

    @property
    def tech_list(self):
        if not self.technologies:
            return []
        return [t.strip() for t in self.technologies.split(',') if t.strip()]

class Education(models.Model):
    university_uz = models.CharField(max_length=150, verbose_name=_("University (UZ)"))
    university_en = models.CharField(max_length=150, verbose_name=_("University (EN)"))
    university_ru = models.CharField(max_length=150, verbose_name=_("University (RU)"))
    
    degree_uz = models.CharField(max_length=150, verbose_name=_("Degree / Diploma (UZ)"))
    degree_en = models.CharField(max_length=150, verbose_name=_("Degree / Diploma (EN)"))
    degree_ru = models.CharField(max_length=150, verbose_name=_("Degree / Diploma (RU)"))

    field_uz = models.CharField(max_length=150, verbose_name=_("Field of Study (UZ)"))
    field_en = models.CharField(max_length=150, verbose_name=_("Field of Study (EN)"))
    field_ru = models.CharField(max_length=150, verbose_name=_("Field of Study (RU)"))

    start_date = models.DateField()
    end_date = models.DateField(blank=True, null=True, help_text="Leave blank if current")
    is_current = models.BooleanField(default=False)

    description_uz = models.TextField(verbose_name=_("Description (UZ)"), blank=True)
    description_en = models.TextField(verbose_name=_("Description (EN)"), blank=True)
    description_ru = models.TextField(verbose_name=_("Description (RU)"), blank=True)

    class Meta:
        ordering = ['-start_date']
        verbose_name = _("Education")
        verbose_name_plural = _("Education")

    def __str__(self):
        return f"{self.degree} - {self.university}"

    @property
    def university(self):
        lang = get_language()
        return getattr(self, f'university_{lang}', self.university_uz) or self.university_uz

    @property
    def degree(self):
        lang = get_language()
        return getattr(self, f'degree_{lang}', self.degree_uz) or self.degree_uz

    @property
    def field(self):
        lang = get_language()
        return getattr(self, f'field_{lang}', self.field_uz) or self.field_uz

    @property
    def description(self):
        lang = get_language()
        return getattr(self, f'description_{lang}', self.description_uz) or self.description_uz

class LearningItem(models.Model):
    title_uz = models.CharField(max_length=150, verbose_name=_("Title (UZ)"))
    title_en = models.CharField(max_length=150, verbose_name=_("Title (EN)"))
    title_ru = models.CharField(max_length=150, verbose_name=_("Title (RU)"))

    category_uz = models.CharField(max_length=100, verbose_name=_("Category/Type (UZ)"), help_text="e.g. self-learning, course, workshop")
    category_en = models.CharField(max_length=100, verbose_name=_("Category/Type (EN)"), help_text="e.g. self-learning, course, workshop")
    category_ru = models.CharField(max_length=100, verbose_name=_("Category/Type (RU)"), help_text="e.g. self-learning, course, workshop")

    date = models.DateField(blank=True, null=True)
    
    description_uz = models.TextField(verbose_name=_("Description (UZ)"), blank=True)
    description_en = models.TextField(verbose_name=_("Description (EN)"), blank=True)
    description_ru = models.TextField(verbose_name=_("Description (RU)"), blank=True)

    url = models.URLField(blank=True, null=True, verbose_name=_("Reference URL"))
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order', '-date']
        verbose_name = _("Learning Item")
        verbose_name_plural = _("Education & Learning Timeline")

    def __str__(self):
        return f"{self.title} ({self.category})"

    @property
    def title(self):
        lang = get_language()
        return getattr(self, f'title_{lang}', self.title_uz) or self.title_uz

    @property
    def category(self):
        lang = get_language()
        return getattr(self, f'category_{lang}', self.category_uz) or self.category_uz

    @property
    def description(self):
        lang = get_language()
        return getattr(self, f'description_{lang}', self.description_uz) or self.description_uz

class Achievement(models.Model):
    title_uz = models.CharField(max_length=150, verbose_name=_("Title (UZ)"))
    title_en = models.CharField(max_length=150, verbose_name=_("Title (EN)"))
    title_ru = models.CharField(max_length=150, verbose_name=_("Title (RU)"))

    description_uz = models.TextField(verbose_name=_("Description (UZ)"), blank=True)
    description_en = models.TextField(verbose_name=_("Description (EN)"), blank=True)
    description_ru = models.TextField(verbose_name=_("Description (RU)"), blank=True)

    date = models.DateField()
    
    organization_uz = models.CharField(max_length=150, verbose_name=_("Organization (UZ)"), blank=True)
    organization_en = models.CharField(max_length=150, verbose_name=_("Organization (EN)"), blank=True)
    organization_ru = models.CharField(max_length=150, verbose_name=_("Organization (RU)"), blank=True)

    image = models.ImageField(upload_to="portfolio/achievements/", blank=True, null=True)
    external_url = models.URLField(blank=True, null=True)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order', '-date']
        verbose_name = _("Achievement")
        verbose_name_plural = _("Achievements")

    def __str__(self):
        return self.title

    @property
    def title(self):
        lang = get_language()
        return getattr(self, f'title_{lang}', self.title_uz) or self.title_uz

    @property
    def description(self):
        lang = get_language()
        return getattr(self, f'description_{lang}', self.description_uz) or self.description_uz

    @property
    def organization(self):
        lang = get_language()
        return getattr(self, f'organization_{lang}', self.organization_uz) or self.organization_uz
