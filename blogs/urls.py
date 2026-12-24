
from django.urls import path
from . import views

urlpatterns = [

    path('<slug:category_slug>/', views.posts_by_category, name='post_by_category'),
    path('<slug:category_slug>/<slug:slug>/', views.blogs, name='blogs'),
]
