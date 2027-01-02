from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.shortcuts import render
from django.urls import path, include
from . import views

from blogs import views as BlogsView
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('category/', include('blogs.urls')),
    path('blog/search/', BlogsView.search, name='search'),

    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    path('dashboard/', views.dashboard, name='dashboard'),
    path('dashboard/categories/', views.categories, name='dashboard_categories'),
    path('dashboard/categories/add/', views.add_category, name='add_category'),
    path('dashboard/categories/edit/<int:pk>/', views.edit_category, name='edit_category'),
    path('dashboard/posts/<int:pk>/delete/', views.delete_post, name='delete_post'),
    path('test-404/', lambda request: render(request, '404.html', status=404)),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)