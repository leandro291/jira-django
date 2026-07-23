from django.db import models
from workspaces.models import Workspace
from django.conf import settings

# Create your models here.
class Project(models.Model):
    workspace = models.ForeignKey(
        Workspace,
        on_delete=models.CASCADE,
        related_name='projects',
    )

    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'projects'
        verbose_name_plural = 'projects'
        verbose_name = 'project'

    def __str__(self):
        return self.name

class Tag(models.Model):
    workspace = models.ForeignKey(
        Workspace,
        on_delete=models.CASCADE,
        related_name='tags',
    )
    name = models.CharField(max_length=100)
    color_hex = models.CharField(max_length=7, default='#000000')

    def __str__(self):
        return self.name

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['workspace','name'], name='unique_tag_project'),]
        db_table = 'tags'
        verbose_name_plural = 'tags'
        verbose_name = 'tag'

class Issue(models.Model):

    class Status(models.TextChoices):
        BACKLOG = 'BACKLOG', 'Backlog'
        TODO = 'TODO', 'Por hacer'
        IN_PROGRESS = 'IN_PROGRESS', 'En progreso'
        IN_PREVIEW = 'IN_PREVIEW', 'En revision'
        DONE = 'DONE', 'Completado'
        CANCELLED = 'CANCELLED', 'Cancelado'

    class Priority(models.TextChoices):
        LOW = 'LOW', 'Baja'
        MEDIUM = 'MEDIUM', 'Media'
        HIGH = 'HIGH', 'Alta'
        URGENT = 'URGENT', 'Urgente'

    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name='issues',
    )

    title = models.CharField(max_length=255)
    description = models.TextField()
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.BACKLOG,
    )
    priority = models.CharField(
        max_length=20,
        choices=Priority.choices,
        default=Priority.LOW,
    )

    reporter = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='reporters',
    )

    assignee = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='assignees',
    )

    parent_issue = models.ForeignKey(
        'self',
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='sub_issues',
    )

    due_date = models.DateField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'issues'
        verbose_name_plural = 'issues'
        verbose_name = 'issue'


