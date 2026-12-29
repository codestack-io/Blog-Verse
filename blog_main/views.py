from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.forms import AuthenticationForm
from django.db.models import Count, Q
from django.shortcuts import redirect, render
from .forms import RegistrationForm
from blogs.models import category, blog
from django.contrib import auth
from django.contrib.auth.decorators import login_required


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
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(
                request,
                'Your account has been created successfully!'
            )
            return redirect('register')
    else:
        form = RegistrationForm()
    context = {'form': form}
    return render(request, 'register.html', context)


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user= auth.authenticate(request, username=username, password=password)
            if user is not None:
                  auth.login(request,user)
            
            return redirect('dashboard')
    else:
        form = AuthenticationForm()
    context = {'form': form}

    return render(request, 'login.html', context)

def logout_view(request):
    auth.logout(request)
    return redirect('home')

@login_required(login_url='login')
def dashboard(request):
    posts = (blog.objects
             .filter(author=request.user)
             .select_related('category')
             .order_by('-created_at'))
    total = posts.count()
    published = posts.filter(status='published').count()

    categories = category.objects.annotate(
        published_count=Count('blog', filter=Q(blog__status='published'))
    ).order_by('category_name')

    return render(request, 'dashboard/dashboard.html', {
        'posts': posts,
        'total': total,
        'published': published,
        'drafts': total - published,
        'categories': categories,
    })

def categories (request):
      return render(request, 'dashboard/categories.html', {
        'categories': category.objects.annotate(
            published_count=Count('blog', filter=Q(blog__status='published'))
        ).order_by('category_name')
      })

def add_category(request):
    return render(request, 'dashboard/add_category.html')
