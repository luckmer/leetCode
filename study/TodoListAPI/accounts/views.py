from django.contrib.auth.models import User
from pydantic import ValidationError, validate_email
from rest_framework.permissions import AllowAny
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.views import APIView


class RegisterView(APIView):
    permission_classes = [AllowAny]

    def post(self, request: Request) -> Response:
        username = str(request.data.get("username", "")).strip()
        password = str(request.data.get("password", ""))
        email = str(request.data.get("email", "")).strip()

        if len(username) < 8 or len(password) < 8:
            return self.error("Username and password need at least 8 characters.")

        try:
            validate_email(email)
        except ValidationError:
            return self.error("Enter a valid email address.")

        if User.objects.filter(username=username).exists():
            return self.error("Username already exists.")

        User.objects.create_user(username=username, password=password, email=email)
        return Response({"username": username}, status=201)

    def error(self, message: str) -> Response:
        return Response({"detail": message}, status=400)
