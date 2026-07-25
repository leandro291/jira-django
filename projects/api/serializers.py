from rest_framework import serializers
from rest_framework.serializers import ModelSerializer
from projects.models import Project, Issue


class ProjectReadSerializer(ModelSerializer):
    workspace_name = serializers.CharField(source='workspace.name', read_only=True)

    class Meta:
        model = Project
        fields = ('id', 'workspace', 'workspace_name', 'name', 'description', 'created_at')


class ProjectWriteSerializer(ModelSerializer):
    class Meta:
        model = Project
        fields = ('workspace', 'name', 'description')


class IssueReadSerializer(ModelSerializer):
    project_name = serializers.CharField(source='project.name', read_only=True)
    reporter_username = serializers.CharField(source='reporter.username', read_only=True)
    assignee_username = serializers.CharField(source='assignee.username', read_only=True, default=None)
    tags_names = serializers.SerializerMethodField()

    class Meta:
        model = Issue
        fields = (
            'id', 'project', 'project_name', 'title', 'description',
            'status', 'priority', 'reporter', 'reporter_username',
            'assignee', 'assignee_username', 'parent_issue',
            'tags', 'tags_names', 'due_date', 'created_at', 'updated_at'
        )

    def get_tags_names(self, obj):
        return list(obj.tags.values_list('name', flat=True))


class IssueWriteSerializer(ModelSerializer):
    class Meta:
        model = Issue
        fields = (
            'id', 'title', 'description', 'status', 'priority',
            'assignee', 'parent_issue', 'tags', 'due_date'
        )
        read_only_fields = ('id',)

    def validate_parent_issue(self, value):
        if value:
            project_id = self.context['view'].kwargs.get('project_pk')
            if str(value.project_id) != str(project_id):
                raise serializers.ValidationError(
                    'La issue padre debe pertenecer al mismo proyecto.'
                )
        return value
