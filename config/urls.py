from django.contrib import admin
from django.urls import path, include
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.conf import settings
from django.conf.urls.static import static

@api_view(["GET"])
def api_root(request):
    return Response({
        "message": "Blog API berhasil dijalankan.",
        "version": "1.0.0",
        "status": "success",
    })

urlpatterns = [
    path('admin/', admin.site.urls),
    path("api/", api_root, name="api_root"),
    path("api/auth/", include("accounts.urls")),
    path("api/", include("articles.urls")),
]

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT,
    )