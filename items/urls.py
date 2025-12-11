from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ItemViewSet, report_items_by_category, external_github_user

router = DefaultRouter()
router.register(r"items", ItemViewSet, basename="items")

urlpatterns = [
    path("", include(router.urls)),
    path("report/categories/", report_items_by_category),
    path("external/github/<str:username>/", external_github_user),
]
