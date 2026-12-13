
from rest_framework import serializers
from .models import Article, Tag, Category, Comment


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name", "slug", "description", "created_at"]
        read_only_fields = ["id", "slug", "created_at"]


class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = ["id", "name", "slug"]
        read_only_fields = ["id", "slug"]
        

class ArticleSerializer(serializers.ModelSerializer):
    author = serializers.StringRelatedField(read_only=True)

    category = serializers.SlugRelatedField(
        slug_field="slug",
        queryset=Category.objects.all(),
        required=False,
        allow_null=True,
    )

    tags = serializers.SlugRelatedField(
        slug_field="slug",
        queryset=Tag.objects.all(),
        many=True,
        required=False,
    )

    category_name = serializers.CharField(
        source="category.name",
        read_only=True,
        allow_null=True,
    )

    tags_detail = TagSerializer(
        source="tags",
        many=True,
        read_only=True,
    )

    thumbnail_url = serializers.SerializerMethodField()

    class Meta:
        model = Article
        fields = [
            "id",
            "title",
            "slug",
            "excerpt",
            "content",
            "thumbnail",
            "thumbnail_url",
            "author",
            "category",
            "category_name",
            "tags",
            "tags_detail",
            "status",
            "created_at",
            "updated_at",
            "published_at",
        ]

        read_only_fields = [
            "id",
            "slug",
            "author",
            "created_at",
            "updated_at",
            "published_at",
        ]

    def get_thumbnail_url(self, obj):
        if not obj.thumbnail:
            return None

        request = self.context.get("request")
        url = obj.thumbnail.url

        if request is not None:
            return request.build_absolute_uri(url)

        return url
    

class CommentSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(
        write_only=True,
        required=False,
        allow_blank=True,
    )

    class Meta:
        model = Comment
        fields = [
            "id",
            "name",
            "email",
            "content",
            "status",
            "created_at",
        ]
        read_only_fields = ["id", "created_at", "status"]

    def validate(self, attrs):
        request = self.context.get("request")

        if request and not request.user.is_authenticated:
            if not attrs.get("name", "").strip():
                raise serializers.ValidationError({
                    "name": "Nama wajib diisi."
                })

            if not attrs.get("email", "").strip():
                raise serializers.ValidationError({
                    "email": "Email wajib diisi untuk komentar tamu."
                })

        return attrs


class AdminCommentSerializer(serializers.ModelSerializer):
    article_title = serializers.CharField(
        source="article.title",
        read_only=True,
    )
    username = serializers.CharField(
        source="user.username",
        read_only=True,
        allow_null=True,
    )

    class Meta:
        model = Comment
        fields = [
            "id",
            "article",
            "article_title",
            "user",
            "username",
            "name",
            "email",
            "content",
            "status",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "id",
            "article",
            "article_title",
            "user",
            "username",
            "name",
            "email",
            "content",
            "created_at",
            "updated_at",
        ]