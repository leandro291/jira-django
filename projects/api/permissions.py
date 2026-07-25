from rest_framework import permissions
from workspaces.models import WorkspaceMember
from projects.models import Project


class IsProjectMember(permissions.BasePermission):
    def has_permission(self, request, view):
        project_pk = view.kwargs.get('project_pk')
        if not project_pk:
            return False
        try:
            project = Project.objects.get(pk=project_pk)
        except Project.DoesNotExist:
            return False
        return WorkspaceMember.objects.filter(
            workspace=project.workspace,
            user=request.user
        ).exists()


class IsProjectEditor(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        project_pk = view.kwargs.get('project_pk')
        if not project_pk:
            return False
        try:
            project = Project.objects.get(pk=project_pk)
        except Project.DoesNotExist:
            return False
        return WorkspaceMember.objects.filter(
            workspace=project.workspace,
            user=request.user,
            role__in=[WorkspaceMember.Role.OWNER, WorkspaceMember.Role.ADMIN]
        ).exists()


class IsProjectReader(permissions.BasePermission):
    def has_permission(self, request, view):
        project_pk = view.kwargs.get('project_pk')
        if not project_pk:
            return False
        try:
            project = Project.objects.get(pk=project_pk)
        except Project.DoesNotExist:
            return False
        membership = WorkspaceMember.objects.filter(
            workspace=project.workspace,
            user=request.user
        ).first()
        if not membership:
            return False
        if request.method in permissions.SAFE_METHODS:
            return True
        if request.method == 'POST':
            return membership.role in [
                WorkspaceMember.Role.OWNER,
                WorkspaceMember.Role.ADMIN,
                WorkspaceMember.Role.MEMBER,
            ]
        return membership.role in [
            WorkspaceMember.Role.OWNER,
            WorkspaceMember.Role.ADMIN,
        ]
