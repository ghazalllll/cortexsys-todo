from django.shortcuts import get_object_or_404
from rest_framework import generics, permissions
from .models import Task
from .serializers import TaskSerializer
from .permissions import IsTaskOwner

class TaskListCreate(generics.ListCreateAPIView):
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated] 
    def get_queryset(self):
        qs = Task.objects.filter(user=self.request.user).order_by("-created_at")
        s = self.request.query_params.get("status")
        p = self.request.query_params.get("priority")
        if s: qs = qs.filter(status=s)
        if p: qs = qs.filter(priority=p)
        return qs
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class TaskDetail(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated, IsTaskOwner]
    queryset = Task.objects.all()  

    def get_object(self):
        obj = get_object_or_404(Task, pk=self.kwargs["pk"])
        self.check_object_permissions(self.request, obj)  
        return obj
