from rest_framework import permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from .serializers import RegisterSerializer, UserOut

class RegisterView(APIView):
    permission_classes = [permissions.AllowAny]  # عمومی
    def post(self, request):
        s = RegisterSerializer(data=request.data)
        if s.is_valid():
            u = s.save()
            return Response(UserOut(u).data, status=status.HTTP_201_CREATED)
        return Response(s.errors, status=400)

class MeView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    def get(self, request):
        return Response(UserOut(request.user).data)
