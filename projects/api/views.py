from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from projects.api.serializers import (
    ProjectReadSerializer,
    ProjectWriteSerializer,
    IssueReadSerializer,
    IssueWriteSerializer,
)
from projects.api.permissions import IsProjectMember, IsProjectReader
from projects.models import Project, Issue


class ProjectViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Project.objects.filter(
            workspace__members=self.request.user
        ).select_related('workspace')

    def get_serializer_class(self):
        if self.action in ('create', 'update', 'partial_update'):
            return ProjectWriteSerializer
        return ProjectReadSerializer

    def perform_destroy(self, instance):
        instance.soft_delete()


class IssueViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated, IsProjectMember, IsProjectReader]

    def get_queryset(self):
        project_pk = self.kwargs['project_pk']
        return Issue.objects.filter(
            project_id=project_pk
        ).select_related(
            'project', 'reporter', 'assignee', 'parent_issue'
        ).prefetch_related('tags')

    def get_serializer_class(self):
        if self.action in ('create', 'update', 'partial_update'):
            return IssueWriteSerializer
        return IssueReadSerializer

    def perform_create(self, serializer):
        project = Project.objects.get(pk=self.kwargs['project_pk'])
        serializer.save(reporter=self.request.user, project=project)

    def perform_destroy(self, instance):
        instance.soft_delete()
