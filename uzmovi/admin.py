from django.contrib import admin
from django.utils.html import format_html
from .models import *


@admin.register(Story)
class StoryAdmin(admin.ModelAdmin):
    list_display = ('story_nom',)
    fields = ('story_nom', 'img')


admin.site.register(Main_banner)
@admin.register(Cartoon)
class CartoonAdmin(admin.ModelAdmin):
    list_display = ('title', 'image_preview', 'position', 'is_active')
    list_editable = ('position', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('title',)
    fields = ('position', 'title', 'image', 'is_active')

    @admin.display(description='Rasm')
    def image_preview(self, obj):
        if not obj.image:
            return '-'
        return format_html(
            '<img src="{}" width="60" height="40" style="object-fit: cover;" />',
            obj.image.url,
        )


@admin.register(CartoonTwo)
class CartoonTwoAdmin(CartoonAdmin):
    list_display = ('title', 'category', 'image_preview', 'position', 'is_active')
    search_fields = ('title', 'category')
    fields = ('position', 'category', 'title', 'image', 'is_active')


admin.site.register(Categoriya)
admin.site.register(Janri)
admin.site.register(Yili)
admin.site.register(Mamlakati)
admin.site.register(Movies)
admin.site.register(Movie)


@admin.register(TopMovie)
class TopMovieAdmin(admin.ModelAdmin):
    list_display = ('title', 'position', 'content_type', 'is_active')
    list_editable = ('position', 'is_active')
    list_filter = ('content_type', 'is_active')
    search_fields = ('title',)
    fields = ('position', 'title', 'content_type', 'image', 'is_active')


@admin.register(NewsArticle)
class NewsArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'published_at', 'views_count', 'position', 'is_featured', 'is_active')
    list_editable = ('position', 'is_featured', 'is_active')
    list_filter = ('category', 'is_featured', 'is_active')
    search_fields = ('title', 'category')
    fields = (
        'position',
        'title',
        'category',
        'summary',
        'paragraphs',
        'image',
        'published_at',
        'views_count',
        'is_featured',
        'is_active',
    )
