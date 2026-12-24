from django.shortcuts import render, get_object_or_404
from .models import blog, category


def posts_by_category(request, category_slug):
    current_category = get_object_or_404(category, slug=category_slug)
    posts = (blog.objects
             .filter(status='published', category=current_category)
             .select_related('category', 'author')
             .order_by('-created_at'))
    return render(request, 'post_by_category.html', {
        'category': current_category,
        'posts': posts,
        'categories': category.objects.all().order_by('category_name'),
    })


def blogs(request, category_slug, slug):
    post = get_object_or_404(blog, slug=slug, category__slug=category_slug,
                             status='published')
    return render(request, 'blogs.html', {'post': post})