from django.shortcuts import get_object_or_404
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.request import Request
from .models import Todo
import json


from .serializers import TodoSerializer

# Create your views here.


class TodoListView(APIView):
    permission_classes = (IsAuthenticated,)

    def get(self, request: Request):
        todos = Todo.objects.filter(user=request.user).order_by("id")
        return Response(TodoSerializer(todos, many=True).data)

    def post(self, request: Request):
        serializer = TodoSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(user=request.user)
        return Response(serializer.data, status=201)


class TodoDetailView(APIView):
    permission_classes = (IsAuthenticated,)

    def get_object(self, pk: int) -> Todo:
        return get_object_or_404(Todo, pk=pk, user=self.request.user)

    def put(self, request: Request, pk: int):
        serializer = TodoSerializer(self.get_object(pk), data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def delete(self, request: Request, pk: int):
        self.get_object(pk).delete()
        return Response(status=204)
