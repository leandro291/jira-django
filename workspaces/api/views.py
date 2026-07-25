from rest_framework import viewsets, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.db.models import Count

from workspaces.api.serializers import (
    WorkspaceReadSerializer,
    WorkspaceWriteSerializer,
    WorkspaceMemberReadSerializer,
    WorkspaceMemberWriteSerializer,
)
from workspaces.models import Workspace, WorkspaceMember


class WorkspaceViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Workspace.objects.filter(
            members=self.request.user
        ).annotate(members_count=Count('workspace_members'))

    def get_serializer_class(self):
        if self.action in ('create', 'update', 'partial_update'):
            return WorkspaceWriteSerializer
        return WorkspaceReadSerializer

    def perform_create(self, serializer):
        workspace = serializer.save()
        WorkspaceMember.objects.create(
            workspace=workspace,
            user=self.request.user,
            role=WorkspaceMember.Role.ADMIN
        )

    def perform_destroy(self, instance):
        instance.soft_delete()


class WorkspaceMemberViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        workspace_pk = self.kwargs['workspace_pk']
        return WorkspaceMember.objects.filter(
            workspace_id=workspace_pk
        ).select_related('user')

    def get_serializer_class(self):
        if self.action in ('create', 'update', 'partial_update'):
            return WorkspaceMemberWriteSerializer
        return WorkspaceMemberReadSerializer
