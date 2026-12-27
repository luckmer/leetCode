from django.urls import path
from . import views

urlpatterns = [
    path("posts/", views.index, name="index"),
    path("create/", views.create_blog, name="create"),
    path("posts/<int:post_id>/", views.get_single_post),
    path("posts/<int:post_id>/", views.delete_blog),
]
