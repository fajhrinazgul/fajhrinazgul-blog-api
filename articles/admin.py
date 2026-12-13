
from django.contrib import admin
from .models import Article, Category, Tag


from .models import Article, Category, Tag


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug", "created_at")
    search_fields = ("name", "description")
    readonly_fields = ("slug", "created_at")


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ("name", "slug")
    search_fields = ("name",)
    readonly_fields = ("slug",)

@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "author",
        "status",
        "created_at",
        "published_at",
    )
    list_filter = ("status", "created_at")
    search_fields = ("title", "content", "author__username")
    readonly_fields = ("slug", "created_at", "updated_at", "published_at")
    prepopulated_fields = {}
