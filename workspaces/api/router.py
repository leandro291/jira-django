from rest_framework.routers import DefaultRouter
from workspaces.api.views import WorkspaceViewSet

router_workspaces = DefaultRouter()

router_workspaces.register('workspaces', WorkspaceViewSet, basename='workspaces')