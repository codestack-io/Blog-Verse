from django.shortcuts import render, get_object_or_404
from .models import blog, category


def posts_by_category(request, category_id):
    current_category = get_object_or_404(category, pk=category_id)
    posts = (
        blog.objects
        .filter(status='published', category=current_category)
        .select_related('category', 'author')
        .order_by('-created_at')
    )
    context = {
        'category': current_category,
        'posts': posts,
        'categories': category.objects.all().order_by('category_name'),
    }
    return render(request, 'post_by_category.html', context)