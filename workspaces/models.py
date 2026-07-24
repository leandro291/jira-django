from django.db import models
from django.conf import settings
from projects.models import SoftDeleteModel

# Create your models here.
class Workspace(SoftDeleteModel):
    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    members = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        through='WorkspaceMember',
        related_name='workspaces'
    )

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'workspace'
        verbose_name_plural = 'workspaces'
        verbose_name = 'workspace'

class WorkspaceMember(models.Model):

    class Role(models.TextChoices):
        OWNER = 'OWNER', 'Propietario'
        ADMIN = 'ADMIN', 'Administrador'
        MEMBER = 'MEMBER', 'Miembro'
        GUEST = 'GUEST', 'Invitado'

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='memberships',
    )

    workspace = models.ForeignKey(
        Workspace,
        on_delete=models.CASCADE,
        related_name='workspace_members',
    )

    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.MEMBER,
    )

    joined_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user} - {self.workspace.name} ({self.role})"

    class Meta:
        db_table = 'workspace_membership'
        verbose_name_plural = 'workspace_memberships'
        verbose_name = 'workspace_membership'
        constraints = [
            models.UniqueConstraint(fields=['user', 'workspace'],
                                    name='unique_workspace_member')
        ]


