

from django.conf import settings
from django.conf.urls.static import static
from django.urls import path, include
from blog_main import settings
from django.shortcuts import render
from . import views
from django.contrib import admin
from django.urls import path
from blogs import views as BlogsView 

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('category/',include('blogs.urls')),
    path('test-404/', lambda request: render(request, '404.html', status=404)),
    path('blog/search/', BlogsView.search, name = 'search'),
    path('register/', views.register , name='register'),
    path('login/', views.login_view , name='login'),
    path('logout/', views.logout_view , name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
] + static (settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
