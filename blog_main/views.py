from django.db.models import Count, Q
from django.shortcuts import render
from blogs.models import category, blog


def home(request):
    # All categories, with a count of PUBLISHED posts only (drafts are not counted)
    categories = category.objects.annotate(
        published_count=Count('blog', filter=Q(blog__status='published'))
    ).order_by('category_name')

    # Featured + published posts, newest first
    featured_blogs = (
        blog.objects
        .filter(is_featured=True, status='published')
        .select_related('category', 'author')
        .order_by('-created_at')[:6]
    )

    recent_blogs= (
        blog.objects
        .filter(is_featured=False, status='published')
        .select_related('category', 'author')
        .order_by('-created_at')[:6]
        
        
        )

    
    context = {
        'categories': categories,
        'featured_blogs': featured_blogs,
        'recent_blogs': recent_blogs,
    }
    return render(request, 'home.html', context)

def register(request):
    return render(request, 'register.html')
def login_view(request):
    return render(request, 'login.html')
