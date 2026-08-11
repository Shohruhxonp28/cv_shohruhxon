from django.contrib import admin
from django.utils.translation import gettext_lazy as _
from markdownx.admin import MarkdownxModelAdmin
from .models import BlogCategory, BlogTag, BlogPost

@admin.register(BlogCategory)
class BlogCategoryAdmin(admin.ModelAdmin):
    list_display = ('name_uz', 'name_en', 'name_ru', 'slug')
    prepopulated_fields = {'slug': ('name_uz',)}

@admin.register(BlogTag)
class BlogTagAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}

@admin.register(BlogPost)
class BlogPostAdmin(MarkdownxModelAdmin):
    list_display = ('title_uz', 'category', 'status', 'featured', 'views', 'pub_date')
    list_editable = ('status', 'featured')
    list_filter = ('status', 'featured', 'category')
    search_fields = ('title_uz', 'content_uz')
    prepopulated_fields = {'slug': ('title_uz',)}
    fieldsets = (
        (_('General Details'), {
            'fields': ('title_uz', 'title_en', 'title_ru', 'slug', 'author', 'cover_image', 'category', 'tags')
        }),
        (_('Excerpts'), {
            'fields': ('excerpt_uz', 'excerpt_en', 'excerpt_ru')
        }),
        (_('Contents'), {
            'fields': ('content_uz', 'content_en', 'content_ru')
        }),
        (_('Status & Publication'), {
            'fields': ('status', 'featured', 'views', 'pub_date')
        }),
        (_('SEO Settings'), {
            'fields': (
                ('seo_title_uz', 'seo_title_en', 'seo_title_ru'),
                ('seo_description_uz', 'seo_description_en', 'seo_description_ru')
            ),
            'classes': ('collapse',),
        }),
    )
