from rest_framework import viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.db.models import Count
import requests
import os

from .models import Item
from .serializers import ItemSerializer


class ItemViewSet(viewsets.ModelViewSet):
    queryset = Item.objects.all().order_by("-created_at")
    serializer_class = ItemSerializer


@api_view(["GET"])
def report_items_by_category(request):
    data = Item.objects.values("category").annotate(count=Count("id"))
    return Response(list(data))


@api_view(["GET"])
def external_github_user(request, username):
    url = f"https://api.github.com/users/{username}"
    token = os.environ.get("GITHUB_TOKEN")

    headers = {"Authorization": f"token {token}"} if token else {}

    r = requests.get(url, headers=headers)

    return Response(r.json(), status=r.status_code)
