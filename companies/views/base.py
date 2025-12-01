from rest_framework.views import APIView

from companies.utils.exceptions import NotFoundEmployer, NotFoundGroup, NotFoundTaskStatus, NotFoundTask
from companies.models import Employer, Enterprise, Task, TaskStatus

from accounts.models import Group

class base(APIView):
    def get_enterprise_id(self, user_id) -> None:
        employer = Employer.objects.filter(user_id=user_id).first()
        owner = Enterprise.objects.filter(user_id=user_id).first()

        if employer:
            return employer.enterprise_id
        
        return owner.id

    def get_employer(self, employer_id, user_id) -> None:
        enterprise_id = self.get_enterprise_id(user_id)

        employer = Employer.objects.filter(id=employer_id, enterprise_id=enterprise_id).first()

        if not employer:
            raise NotFoundEmployer()
        
        return employer
    
    def get_group(self, group_id, enterprise_id) -> None:
        group = Group.objects.values('name').filter(id=group_id, enterprise_id=enterprise_id).first()

        if not group:
            raise NotFoundGroup()

        return group