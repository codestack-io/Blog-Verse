from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django import forms
from django.utils.text import slugify
from blogs.models import category

class RegistrationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

class CategoryForm(forms.ModelForm):
    class Meta:
        model = category
        fields = ['category_name']

    def clean_category_name(self):
        name = self.cleaned_data['category_name'].strip()
        slug = slugify(name)
        if not slug:
            raise forms.ValidationError('Use English letters or numbers.')
        if category.objects.filter(slug=slug).exists():
            raise forms.ValidationError('This category already exists.')
        return name
