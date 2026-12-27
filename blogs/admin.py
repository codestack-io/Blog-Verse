from django.contrib import admin
from .models import category, blog
from .models import socialLink


class BlogAdmin(admin.ModelAdmin):
    prepopulated_fields = {
        'slug': ('title',)
    }
    list_display = ('title', 'category', 'author', 'status', 'is_featured', 'created_at')
    search_fields = ('id','title', 'category__category_name', 'author__username')
    list_editable = ('status', 'is_featured')  

admin.site.register(category)
admin.site.register(blog, BlogAdmin)
admin.site.register(socialLink)