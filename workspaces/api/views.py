from rest_framework import status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Count
from rest_framework.viewsets import ModelViewSet
from workspaces.api.serializers import (
    WorkspaceReadSerializer,
    WorkspaceWriteSerializer,
    WorkspaceMemberReadSerializer,
    WorkspaceMemberWriteSerializer,
)
from workspaces.models import Workspace, WorkspaceMember
from rest_framework.permissions import IsAuthenticated

class WorkspaceViewSet(ModelViewSet):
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

    def perform_destroy(self, instance: Workspace):
        instance.soft_delete()

    @action(detail=True, methods=['get', 'post'], url_path='members')
    def members(self, request, pk=None):
        workspace = self.get_object()

        if request.method == 'GET':
            members = WorkspaceMember.objects.filter(workspace=workspace)
            serializer = WorkspaceMemberReadSerializer(members, many=True)
            return Response(serializer.data)

        serializer = WorkspaceWriteSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save(workspace=workspace)
        return Response(serializer.data, status=status.HTTP_200_OK)

    @action(detail=True, methods=['patch'], url_path=r'members/(?P<user_id>[^/.]+)')
    def update_member(self, request, pk=None, user_id=None):
        workspace = self.get_object()
        member = WorkspaceMember.objects.get(workspace=workspace, user_id=user_id)
        serializer = WorkspaceMemberWriteSerializer(member, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    @action(detail=True, methods=['delete'], url_path=r'members/(?P<user_id>[^/.]+)')
    def remove_member(self, request, pk=None, user_id=None):
        workspace = self.get_object()
        WorkspaceMember.objects.filter(workspace=workspace, user_id=user_id).delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


