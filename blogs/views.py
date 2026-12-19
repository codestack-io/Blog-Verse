from django.shortcuts import render
from django.http import HttpResponse


from .models import blog

def posts_by_category(request, category_id):
    posts = blog.objects.filter(status='published', category=category_id)
    context = {
        'posts': posts,
        'category_id': category_id,
    }
    return render(request, 'post_by_category.html', context)
