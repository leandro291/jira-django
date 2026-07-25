from django.utils.text import slugify
from rest_framework.serializers import ModelSerializer, IntegerField, CharField, ValidationError
from workspaces.models import Workspace, WorkspaceMember

class WorkspaceWriteSerializer(ModelSerializer):

    class Meta:
        model = Workspace
        fields = ('name', 'slug')

    def create(self, validated_data):
        if 'slug' not in validated_data:
            validated_data['slug'] = slugify(validated_data['name'])

        return self.Meta.model.objects.create(**validated_data)

class WorkspaceReadSerializer(ModelSerializer):

    members_count = IntegerField(read_only=True)

    class Meta:
        model = Workspace
        fields = ('id', 'name', 'slug', 'created_at', 'members_count')

class WorkspaceMemberWriteSerializer(ModelSerializer):
    class Meta:
        model = WorkspaceMember
        fields = ('user', 'role')

class WorkspaceMemberReadSerializer(ModelSerializer):

    user_username = CharField(source='user.username', read_only=True)

    class Meta:
        model = WorkspaceMember
        fields = ('id', 'user', 'user_username', 'workspace', 'role', 'joined_at')
