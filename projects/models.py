from django.db import models
from django.conf import settings
from cloudinary.models import CloudinaryField
from django.utils import timezone

class SoftDeleteManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(deleted_at__isnull=True)

class SoftDeleteModel(models.Model):
    deleted_at = models.DateTimeField(blank=True, null=True)

    objects = SoftDeleteManager()
    all_objects = models.Manager()

    class Meta:
        abstract = True

    def soft_delete(self):
        self.deleted_at = timezone.now()
        self.save()

    def restore(self):
        self.deleted_at = None
        self.save()

# Create your models here.
class Project(SoftDeleteModel):
    workspace = models.ForeignKey(
        'workspaces.Workspace',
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
        'workspaces.Workspace',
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

class Issue(SoftDeleteModel):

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

    tags = models.ManyToManyField(
        Tag,
        blank=True,
        related_name='issues'
    )

    due_date = models.DateField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'issues'
        verbose_name_plural = 'issues'
        verbose_name = 'issue'

class IssueActivity(models.Model):
    issue = models.ForeignKey(
        Issue,
        on_delete=models.CASCADE,
        related_name='activities',
    )

    actor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='actors',
    )

    field_changes = models.CharField(max_length=50)
    old_value = models.CharField(max_length=50, blank=True, null=True)
    new_value = models.CharField(max_length=50, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        actor_name = self.actor.username if self.actor else "Sistema"
        return f"{actor_name}: {self.field_changes} - {self.new_value}"

    class Meta:
        db_table = 'issue_activities'
        verbose_name_plural = 'issue_activities'
        verbose_name = 'issue_activity'
        ordering = ('-created_at',)

class Attachment(models.Model):
    issue = models.ForeignKey(
        Issue,
        on_delete=models.CASCADE,
        related_name='attachments'
    )
    uploader = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name='attachments'
    )
    file = CloudinaryField('file', folder='attachments')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Archivo para Issue #{self.issue.id}"



