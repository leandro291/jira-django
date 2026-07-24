from django.utils.text import slugify
from rest_framework.serializers import ModelSerializer
from workspaces.models import Workspace, WorkspaceMember

class WorkspaceWriteSerializer(ModelSerializer):

    class Meta:
        model = Workspace
        fields = ('name', 'slug')

    def create(self, validated_data):
        if 'slug' not in validated_data:
            slug = validated_data.pop('slug')
            slug = slugify(validated_data['name'])
            validated_data['slug'] = slug

        return self.Meta.model.objects.create(**validated_data)

class WorkspaceReadSerializer(ModelSerializer):

    class Meta:
        model = Workspace
        fields = ('id', 'name', 'slug', 'created_at')

class WorkspaceMemberWriteSerializer(ModelSerializer):
    class Meta:
        model = WorkspaceMember
        fields = ('user', 'workspace', 'role')

class WorkspaceMemberReadSerializer(ModelSerializer):

    class Meta:
        model = WorkspaceMember
        fields = ('id', 'user', 'workspace', 'role', 'joined_at')
