import json

from django.db.models import Q
from django.http import HttpRequest, HttpResponse, JsonResponse
from django.utils import timezone
from django.views.decorators.csrf import csrf_exempt

from posts.models import Post


def index(request: HttpRequest) -> JsonResponse:
    if request.method != "GET":
        return JsonResponse({"error": "Method not allowed"}, status=405)

    term = request.GET.get("term", "").strip()

    posts = Post.objects.all()

    if term:
        posts = posts.filter(
            Q(title__icontains=term)
            | Q(content__icontains=term)
            | Q(category__icontains=term)
        )

    return JsonResponse(list(posts.values()), safe=False)


@csrf_exempt
def create_blog(request: HttpRequest):
    if request.method != "POST":
        return JsonResponse({"error": "Method not allowed"}, status=405)

    try:
        data = json.loads(request.body)
    except (json.JSONDecodeError, UnicodeDecodeError):
        return JsonResponse({"error": "Invalid JSON"}, status=400)

    errors = {}

    tags = data.get("tags", [])
    if not isinstance(tags, list) or not all(isinstance(t, str) for t in tags):
        errors["tags"] = "Must be a list of strings"

    if errors:
        return JsonResponse({"errors": errors}, status=400)

    post = Post.objects.create(
        title=data["title"],
        content=data["content"],
        category=data["category"],
        tags=tags,
    )

    return JsonResponse(Post.objects.values().get(pk=post.pk), status=201)


@csrf_exempt
def update_blog(request: HttpRequest, post_id: int):
    if request.method != "PUT":
        return JsonResponse({"error": "Method not allowed"}, status=405)

    try:
        data = json.loads(request.body)
    except (json.JSONDecodeError, UnicodeDecodeError):
        return JsonResponse({"error": "Invalid JSON"}, status=400)

    if not isinstance(data, dict):
        return JsonResponse({"error": "Invalid JSON"}, status=400)

    errors = {}

    tags = data.get("tags", [])
    if not isinstance(tags, list) or not all(isinstance(t, str) for t in tags):
        errors["tags"] = "Must be a list of strings"

    if errors:
        return JsonResponse({"errors": errors}, status=400)

    updated = Post.objects.filter(pk=post_id).update(
        title=data["title"],
        content=data["content"],
        category=data["category"],
        tags=tags,
        updatedAt=timezone.now(),
    )

    if not updated:
        return JsonResponse({"error": "Post not found"}, status=404)

    return JsonResponse(Post.objects.values().get(pk=post_id))


@csrf_exempt
def get_single_post(request: HttpRequest, post_id: int) -> JsonResponse:
    if request.method != "GET":
        return JsonResponse({"error": "Method not allowed"}, status=405)

    post = Post.objects.filter(pk=post_id).values().first()

    if post is None:
        return JsonResponse({"error": "Post not found"}, status=404)

    return JsonResponse(post, status=200)


@csrf_exempt
def delete_blog(request: HttpRequest, post_id: int) -> HttpResponse:
    if request.method != "DELETE":
        return JsonResponse({"error": "Method not allowed"}, status=405)

    deleted, _ = Post.objects.filter(pk=post_id).delete()

    if not deleted:
        return JsonResponse({"error": "Post not found"}, status=404)

    return HttpResponse(status=204)
