from rest_framework.routers import DefaultRouter
from projects.api.views import ProjectViewSet, IssueViewSet

router_projects = DefaultRouter()
router_projects.register('projects', ProjectViewSet, basename='projects')

router_projects.register(
    r'projects/(?P<project_pk>\d+)/issues',
    IssueViewSet,
    basename='project-issues'
)
