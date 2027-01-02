from django.shortcuts import get_object_or_404, redirect, render
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.utils.text import slugify
from django.views.decorators.http import require_POST
from django.core.exceptions import PermissionDenied
from .forms import CategoryForm
from blogs.models import blog, category


def get_categories():
    return category.objects.all()


def dashboard(request):
    return render(request, 'dashboard/dashboard.html')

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