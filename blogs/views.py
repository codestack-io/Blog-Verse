from django.shortcuts import render
from django.http import HttpResponse


def posts_by_category(request, category_id):
    posts = Blogs.objects.filter(status='published', category=category_id)
    return HttpResponse(f"This is the posts by category view for category {category_id}.")
