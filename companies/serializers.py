from rest_framework import serializers

from companies.models import Employer, Task
from accounts.models import User_Group, User, Group, Group_Permission

from django.contrib.auth.models import Permission

class EmployersSerializer(serializers.ModelSerializer):
    name = serializers.SerializerMethodField()
    email = serializers.SerializerMethodField()

    class Meta:
        model = Employer
        fields = ('id', 'name', 'email')

    def get_name(self, obj):
        return obj.user.name

    def get_email(self, obj):
        return obj.user.email
    
class EmployerSerializer(serializers.ModelSerializer):
    name = serializers.SerializerMethodField()
    email = serializers.SerializerMethodField()
    groups = serializers.SerializerMethodField()

    class Meta:
        model = Employer
        fields = ('id', 'name', 'email', 'groups')

    def get_name(self, obj):
        return obj.user.name

    def get_email(self, obj):
        return obj.user.email

    def get_groups(self, obj):
        groupsDB = User_Group.objects.filter(user_id=obj.user.id).all()
        groupsDATA = []
        
        for group in groupsDB:
            groupsDATA.append({
                'id': group.group.id,
                'name': group.group.name
            })

        return groupsDATA

class GroupSerializer(serializers.ModelSerializer):
    permissions = serializers.SerializerMethodField()

    class Meta:
        model = Group
        fields = ('id', 'name', 'permissions')

    def get_permissions(self, obj):
        groups = Group_Permission.objects.filter(group_id=obj.id).all()
        permissions = []
        
        for group in groups:
            permissions.append({
                'id': group.permission.id,
                'label': group.permission.name,
                'codename': group.permission.codename
            })

        return permissions
    
class PermissionsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Permission
        fields = ('id', 'name', 'codename')

class TasksSerializer(serializers.ModelSerializer):
    status = serializers.SerializerMethodField()

    class Meta:
        model = Task
        fields = ('id', 
                  'title', 
                  'description', 
                  'due_date', 
                  'created_at', 
                  'status',)

    def get_status(self, obj):
        return obj.status.name

class TaskSerializer(serializers.ModelSerializer):
    status = serializers.SerializerMethodField()
    employer = serializers.SerializerMethodField()

    class Meta:
        model = Task
        fields = ('id', 
                  'title', 
                  'description', 
                  'due_date', 
                  'created_at', 
                  'status',
                  'employer',)

    def get_status(self, obj):
        return obj.status.name
    
    def get_employer(self, obj):
        return EmployerSerializer(obj.employer).data
    
def update(self, instance, validate_data):
    instance.title = validate_data.get('title', instance.title)
    instance.description = validate_data.get('description', instance.description)
    instance.status_id = validate_data.get('status_id', instance.status_id)
    instance.employer_id = validate_data.get('employer_id', instance.employer_id)
    instance.due_date = validate_data.get('due_date', instance.due_date)

    instance.save()
    return instance
