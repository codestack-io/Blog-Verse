from django.contrib import auth, messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.core.exceptions import PermissionDenied
from django.db.models import Count, Q
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.text import slugify
from django.views.decorators.http import require_POST

from blogs.models import blog, category
from .forms import CategoryForm, RegistrationForm


def get_categories():
    # Counts published posts only
    return category.objects.annotate(
        published_count=Count('blog', filter=Q(blog__status='published'))
    ).order_by('category_name')


def home(request):
    published = (blog.objects
                 .filter(status='published')
                 .select_related('category', 'author')
                 .order_by('-created_at'))

    return render(request, 'home.html', {
        'categories': get_categories(),
        'featured_blogs': published.filter(is_featured=True)[:6],
        'recent_blogs': published.filter(is_featured=False)[:6],
    })


def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your account has been created. Please log in.')
            return redirect('login')
    else:
        form = RegistrationForm()

    return render(request, 'register.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            auth.login(request, form.get_user())
            return redirect('dashboard')
    else:
        form = AuthenticationForm()

    return render(request, 'login.html', {'form': form})


@require_POST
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

    return render(request, 'dashboard/dashboard.html', {
        'posts': posts,
        'total': total,
        'published': published,
        'drafts': total - published,
        'categories': get_categories(),
    })


@login_required(login_url='login')
def categories(request):
    if not request.user.is_staff:
        raise PermissionDenied
    return render(request, 'dashboard/categories.html', {'categories': get_categories()})


@login_required(login_url='login')
def add_category(request):
    if not request.user.is_staff:
        raise PermissionDenied

    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            new_category = form.save(commit=False)
            new_category.slug = slugify(new_category.category_name)
            new_category.save()
            return redirect('dashboard_categories')
    else:
        form = CategoryForm()

    return render(request, 'dashboard/add_category.html', {
        'form': form,
        'categories': get_categories(),
    })

def edit_category(request, pk):
    item = get_object_or_404(category, pk=pk)
    if request.method == 'POST':
        form = CategoryForm(request.POST, instance=item)
        if form.is_valid():
            form.save()
            return redirect('dashboard_categories')
    else:
        form = CategoryForm(instance=item)

    return render(request, 'dashboard/edit_category.html', {
        'form': form,
        'categories': get_categories(),
    })

@login_required(login_url='login')
@require_POST
def delete_post(request, pk):
    if not request.user.is_staff:
        raise PermissionDenied
    post = get_object_or_404(blog, pk=pk, author=request.user)
    post.delete()
    messages.success(request, 'Post deleted.')
    return redirect('dashboard')