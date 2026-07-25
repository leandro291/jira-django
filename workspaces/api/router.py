from rest_framework.routers import DefaultRouter
from workspaces.api.views import WorkspaceViewSet, WorkspaceMemberViewSet

router_workspaces = DefaultRouter()
router_workspaces.register('workspaces', WorkspaceViewSet, basename='workspaces')

router_workspaces.register(
    r'workspaces/(?P<workspace_pk>\d+)/members',
    WorkspaceMemberViewSet,
    basename='workspace-members'
)
