from django.db import models

class Enterprise(models.Model):
    name = models.CharField(max_length=175)
    user = models.ForeignKey('accounts.User', on_delete=models.CASCADE)
    def __str__(self):
        return self.name
    
class Employer(models.Model):
    user = models.ForeignKey('accounts.User', on_delete=models.CASCADE)
    enterprise = models.ForeignKey('companies.Enterprise', on_delete=models.CASCADE)

class TaskStatus(models.Model):
    name = models.CharField(max_length=155)
    codename = models.CharField(max_length=100)

    class Meta:
        db_table = 'companies_task_status'

class Task(models.Model):
    title = models.TextField()
    description = models.TextField(null=True)
    due_data = models.DateField(null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(null= True)
    status = models.ForeignKey(TaskStatus, on_delete=models.CASCADE)
    enterprise = models.ForeignKey(Enterprise, on_delete=models.CASCADE)
    employer = models.ForeignKey(Employer, on_delete=models.CASCADE)

    def __str__(self):
        return self.title