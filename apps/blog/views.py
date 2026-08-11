from django.views.generic import ListView, DetailView
from django.db.models import Q
from .models import BlogPost, BlogCategory, BlogTag

class BlogPostListView(ListView):
    model = BlogPost
    template_name = 'blog/post_list.html'
    context_object_name = 'posts'
    paginate_by = 6

    def get_queryset(self):
        queryset = BlogPost.objects.filter(status='published')
        
        # Search query
        q = self.request.GET.get('q')
        if q:
            queryset = queryset.filter(
                Q(title_uz__icontains=q) |
                Q(title_en__icontains=q) |
                Q(title_ru__icontains=q) |
                Q(content_uz__icontains=q) |
                Q(content_en__icontains=q) |
                Q(content_ru__icontains=q)
            )

        # Filter by category slug
        category_slug = self.request.GET.get('category')
        if category_slug:
            queryset = queryset.filter(category__slug=category_slug)

        # Filter by tag slug
        tag_slug = self.request.GET.get('tag')
        if tag_slug:
            queryset = queryset.filter(tags__slug=tag_slug)

        return queryset.distinct()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = BlogCategory.objects.all()
        context['tags'] = BlogTag.objects.all()
        return context

class BlogPostDetailView(DetailView):
    model = BlogPost
    template_name = 'blog/post_detail.html'
    context_object_name = 'post'

    def get_object(self, queryset=None):
        obj = super().get_object(queryset)
        # Increment view count
        obj.views += 1
        obj.save(update_fields=['views'])
        return obj

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Fetch related blog posts
        related = BlogPost.objects.filter(status='published').exclude(pk=self.object.pk)
        if self.object.category:
            related = related.filter(category=self.object.category)
        context['related_posts'] = related[:3]
        return context
