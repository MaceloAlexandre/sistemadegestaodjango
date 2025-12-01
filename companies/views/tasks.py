from companies.views.base import base
from companies.utils.permissions import TasksPermission
from companies.serializers import TaskSerializer, TasksSerializer
from companies.models import Task

from rest_framework.response import Response
from rest_framework.exceptions import APIException

import datetime

class Tasks(base):
    permission_classes = [TasksPermission]

    def get(self, request):
        enterprise_id = self.get_enterprise_id(request.user.id)

        tasks = Task.objects.filter(enterprise_id=enterprise_id).all()

        serializer = TasksSerializer(tasks, many=True)

        return Response({'tasks': serializer.data})
    
    def post(self, request):
        employer_id = request.data.get('employer_id')
        title = request.data.get('title')
        description = request.data.get('description')
        status_id = request.data.get('status_id')
        due_data = request.data.get('due_data')

        employer = self.get_employer(employer_id, request.user.id)
        _status = self.get_status(status_id)

        if not title or len(title) > 125:
            raise APIException('Envie um título válido')
        
        if due_data:
            try:
                due_data = datetime.datetime.strptime(due_data, "%d/%m/%Y %H:%M")
            except ValueError:
                raise APIException('A data deve ter o padrão: d/m/Y H:M', 'data_invalid')
            
        task = Task.objects.create(
            title=title,
            description=description,
            due_data=due_data,
            employer_id=employer_id,
            enterprise_id=employer.enterprise.id,
            status_id=status_id

        )

        serializer = TaskSerializer(task)

        return Response({'task': serializer.data})
    
class TaskDetail(base):
    permission_classes = [TasksPermission]

    def get(self, request, task_id):
        enterprise_id = self.get_enterprise_id(request.id)

        task = self.get_task(task_id, enterprise_id)

        serializer = TaskSerializer(task)

        return Response({'task': serializer.data})
    
    def put(self, request, task_id):
        enterprise_id = self.get_enterprise_id(request.user.id)
        task = self.get_task(task_id, enterprise_id)

        title = request.data.get('title', task.title)
        employer_id = request.data.get('employer_id', task.employer.id)
        description = request.data.get('description', task.description)
        status_id = request.data.get('status_id', task.status.id)
        due_data = request.data.get('due_data', task.due_date)

        self.get_status(status_id)
        self.get_employer(employer_id, request.user.id)

        data = {
            'title': title,
            'description': description,
            'status_id': status_id,
            'employer_id': employer_id,
            'due_data': due_data
        }

        serializer = TaskSerializer(task, data=data, partial=True)

        if not serializer.is_valid():
            raise APIException('Não foi possivel editar a tarefa')
        
        serializer.update(task, serializer.validate_data)

        task.status_id = status_id
        task.employer_id = employer_id
        task.save()

        return Response({'task': serializer.data})
    
    def delete(self, request, task_id):
        enterprise_id = self.get_enterprise_id(request.user.id)

        task = self.get_task(task_id, enterprise_id).delete()

        return Response({'sucess': True})