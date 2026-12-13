
from django.db.models import Q
from django.shortcuts import get_object_or_404

from rest_framework import viewsets, generics
from rest_framework.parsers import MultiPartParser, FormParser, JSONParser
from rest_framework.permissions import IsAuthenticatedOrReadOnly, AllowAny, IsAdminUser
from rest_framework.exceptions import NotFound

from .models import Article, Tag, Category, Comment
from .serializers import ArticleSerializer, CategorySerializer, TagSerializer, CommentSerializer, AdminCommentSerializer
from .permissions import IsAuthorOrAdminOrReadOnly, IsAdminOrReadOnly, IsAdminOrArticleOwner


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all().order_by("name")
    serializer_class = CategorySerializer
    permission_classes = [IsAdminOrReadOnly]
    lookup_field = "slug"


class TagViewSet(viewsets.ModelViewSet):
    queryset = Tag.objects.all().order_by("name")
    serializer_class = TagSerializer
    permission_classes = [IsAdminOrReadOnly]
    lookup_field = "slug"


class ArticleViewSet(viewsets.ModelViewSet):
    serializer_class = ArticleSerializer

    permission_classes = [
        IsAuthenticatedOrReadOnly,
        IsAuthorOrAdminOrReadOnly,
    ]

    parser_classes = [
        JSONParser,
        MultiPartParser,
        FormParser,
    ]

    lookup_field = "slug"

    def get_queryset(self):
        queryset = Article.objects.select_related("author")
        user = self.request.user

        if user.is_authenticated and user.is_staff:
            return queryset

        if user.is_authenticated:
            return queryset.filter(
                Q(status=Article.Status.PUBLISHED)
                | Q(author=user)
            )

        return queryset.filter(status=Article.Status.PUBLISHED)

    def perform_create(self, serializer):
        serializer.save(author=self.request.user)



class ArticleCommentListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = CommentSerializer
    permission_classes = [AllowAny]

    def get_article(self):
        return get_object_or_404(
            Article,
            slug=self.kwargs["slug"],
            status=Article.Status.PUBLISHED,
        )

    def get_queryset(self):
        article = self.get_article()
        is_author = article.author == self.request.user
        print(is_author)
        if is_author:
            return Comment.objects.filter(article=article).select_related("user")
        return Comment.objects.filter(
            article=article,
            status=Comment.Status.APPROVED,
        ).select_related("user")

    def perform_create(self, serializer):
        article = self.get_article()
        user = self.request.user

        if user.is_authenticated:
            serializer.save(
                article=article,
                user=user,
                name=user.username,
                email=user.email,
            )
        else:
            serializer.save(article=article)


class AdminCommentListAPIView(generics.ListAPIView):
    serializer_class = AdminCommentSerializer
    permission_classes = [IsAdminOrArticleOwner]

    def get_queryset(self):
        user = self.request.user

        queryset = Comment.objects.select_related(
            "article",
            "user",
        )

        # Admin dapat melihat komentar di semua artikel.
        if not user.is_staff:
            # Pemilik hanya melihat komentar pada artikelnya.
            queryset = queryset.filter(
                article__author=user
            )

        status = self.request.query_params.get("status")

        if status in [
            Comment.Status.PENDING,
            Comment.Status.APPROVED,
            Comment.Status.REJECTED,
        ]:
            queryset = queryset.filter(status=status)

        return queryset


class AdminCommentDetailAPIView(
    generics.RetrieveUpdateDestroyAPIView
):
    serializer_class = AdminCommentSerializer
    permission_classes = [IsAdminOrArticleOwner]
    queryset = Comment.objects.select_related(
        "article",
        "user",
    )
