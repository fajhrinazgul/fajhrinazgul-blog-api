
from django.urls import path
from rest_framework.routers import DefaultRouter

from .views import (
    ArticleViewSet,
    CategoryViewSet,
    TagViewSet,
    ArticleCommentListCreateAPIView,
    AdminCommentListAPIView,
    AdminCommentDetailAPIView,
)


router = DefaultRouter()
router.register("articles", ArticleViewSet, basename="article")
router.register("categories", CategoryViewSet, basename="category")
router.register("tags", TagViewSet, basename="tag")

urlpatterns = [
    path(
        "articles/<slug:slug>/comments/",
        ArticleCommentListCreateAPIView.as_view(),
        name="article-comments",
    ),
    path(
        "admin/comments/",
        AdminCommentListAPIView.as_view(),
        name="admin-comments",
    ),
    path(
        "admin/comments/<int:pk>/",
        AdminCommentDetailAPIView.as_view(),
        name="admin-comment-detail",
    ),
]

urlpatterns += router.urls
