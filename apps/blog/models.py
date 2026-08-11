import math
from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse
from django.utils.translation import get_language, gettext_lazy as _
from markdownx.models import MarkdownxField

class BlogCategory(models.Model):
    name_uz = models.CharField(max_length=100, verbose_name=_("Category Name (UZ)"))
    name_en = models.CharField(max_length=100, verbose_name=_("Category Name (EN)"))
    name_ru = models.CharField(max_length=100, verbose_name=_("Category Name (RU)"))
    slug = models.SlugField(max_length=100, unique=True)

    class Meta:
        ordering = ['name_uz']
        verbose_name = _("Blog Category")
        verbose_name_plural = _("Blog Categories")

    def __str__(self):
        return self.name

    @property
    def name(self):
        lang = get_language()
        return getattr(self, f'name_{lang}', self.name_uz) or self.name_uz

class BlogTag(models.Model):
    name = models.CharField(max_length=50, unique=True)
    slug = models.SlugField(max_length=50, unique=True)

    class Meta:
        verbose_name = _("Blog Tag")
        verbose_name_plural = _("Blog Tags")

    def __str__(self):
        return self.name

class BlogPost(models.Model):
    STATUS_CHOICES = (
        ('draft', 'Draft'),
        ('published', 'Published'),
    )

    title_uz = models.CharField(max_length=200, verbose_name=_("Title (UZ)"))
    title_en = models.CharField(max_length=200, verbose_name=_("Title (EN)"))
    title_ru = models.CharField(max_length=200, verbose_name=_("Title (RU)"))
    slug = models.SlugField(max_length=200, unique=True)

    excerpt_uz = models.TextField(verbose_name=_("Excerpt (UZ)"), blank=True)
    excerpt_en = models.TextField(verbose_name=_("Excerpt (EN)"), blank=True)
    excerpt_ru = models.TextField(verbose_name=_("Excerpt (RU)"), blank=True)

    content_uz = MarkdownxField(verbose_name=_("Content (UZ)"))
    content_en = MarkdownxField(verbose_name=_("Content (EN)"))
    content_ru = MarkdownxField(verbose_name=_("Content (RU)"))

    cover_image = models.ImageField(upload_to="blog/covers/")
    category = models.ForeignKey(BlogCategory, related_name='posts', on_delete=models.SET_NULL, null=True, blank=True)
    tags = models.ManyToManyField(BlogTag, related_name='posts', blank=True)
    
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='draft')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    pub_date = models.DateTimeField(blank=True, null=True)
    
    featured = models.BooleanField(default=False)
    views = models.IntegerField(default=0)
    author = models.ForeignKey(User, on_delete=models.CASCADE)

    # SEO Metadata
    seo_title_uz = models.CharField(max_length=150, verbose_name=_("SEO Title (UZ)"), blank=True)
    seo_title_en = models.CharField(max_length=150, verbose_name=_("SEO Title (EN)"), blank=True)
    seo_title_ru = models.CharField(max_length=150, verbose_name=_("SEO Title (RU)"), blank=True)

    seo_description_uz = models.CharField(max_length=255, verbose_name=_("SEO Description (UZ)"), blank=True)
    seo_description_en = models.CharField(max_length=255, verbose_name=_("SEO Description (EN)"), blank=True)
    seo_description_ru = models.CharField(max_length=255, verbose_name=_("SEO Description (RU)"), blank=True)

    class Meta:
        ordering = ['-pub_date', '-created_at']
        verbose_name = _("Blog Post")
        verbose_name_plural = _("Blog Posts")

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('blog:post_detail', kwargs={'slug': self.slug})

    @property
    def title(self):
        lang = get_language()
        return getattr(self, f'title_{lang}', self.title_uz) or self.title_uz

    @property
    def excerpt(self):
        lang = get_language()
        return getattr(self, f'excerpt_{lang}', self.excerpt_uz) or self.excerpt_uz

    @property
    def content(self):
        lang = get_language()
        return getattr(self, f'content_{lang}', self.content_uz) or self.content_uz

    @property
    def seo_title(self):
        lang = get_language()
        val = getattr(self, f'seo_title_{lang}', self.seo_title_uz)
        return val if val else self.title

    @property
    def seo_description(self):
        lang = get_language()
        val = getattr(self, f'seo_description_{lang}', self.seo_description_uz)
        return val if val else self.excerpt

    @property
    def reading_time(self):
        content = self.content
        if not content:
            return 1
        word_count = len(content.split())
        minutes = math.ceil(word_count / 200.0)
        return max(1, minutes)
