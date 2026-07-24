from rest_framework.viewsets import ModelViewSet
from workspaces.api.serializers import (
    WorkspaceReadSerializer,
    WorkspaceWriteSerializer,
    WorkspaceMemberReadSerializer,
    WorkspaceMemberWriteSerializer,
)
from workspaces.models import Workspace
from rest_framework.permissions import IsAuthenticated

class WorkspaceViewSet(ModelViewSet):
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Workspace.objects.filter(members=self.request.user)

    def get_serializer_class(self):
        if self.action in ('create', 'update', 'partial_update'):
            return WorkspaceWriteSerializer

        return WorkspaceReadSerializer

    def perform_destroy(self, instance: Workspace):
        instance.soft_delete()

class WorkspaceMemberViewSet(ModelViewSet):
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Workspace.objects.filter(members=self.request.user)

    def get_serializer_class(self):
        if self.action in ('create', 'update', 'partial_update'):
            return WorkspaceMemberWriteSerializer

        return WorkspaceMemberReadSerializer


