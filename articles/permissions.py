
from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsAuthorOrAdminOrReadOnly(BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return True

        user = request.user
        return (
            user.is_authenticated
            and (user.is_staff or obj.author_id == user.id)
        )


class IsAdminOrReadOnly(BasePermission):
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True

        return (
            request.user.is_authenticated
            and request.user.is_staff
        )


class IsAdminOrArticleOwner(BasePermission):
    """
    Admin boleh memoderasi semua komentar.
    Pemilik artikel hanya boleh memoderasi komentar
    pada artikelnya sendiri.
    """

    def has_permission(self, request, view):
        return (
            request.user
            and request.user.is_authenticated
        )

    def has_object_permission(self, request, view, obj):
        if request.user.is_staff:
            return True

        return obj.article.author_id == request.user.id