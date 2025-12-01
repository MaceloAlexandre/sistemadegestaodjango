from .base import base
from companies.utils.permissions import employersPermission, Group_Permission
from companies.models import Employer, Enterprise
from companies.serializers import EmployersSerializer, EmployerSerializer

from accounts.auth import Authentication
from accounts.models import User, User_Group

from rest_framework.views import Response, status
from rest_framework.exceptions import APIException

class Employers(base):
    permission_classes = [employersPermission]

    def get(self, request):
        enterprise_id = self.get_enterprise_id(request.user.id)

        owner_id = Enterprise.objects.values('user_id').filter(id=enterprise_id).first()['user_id']

        employers = Employer.objects.filter(enterprise_id=enterprise_id).exclude(user_id=owner_id).all()

        serializer = EmployersSerializer(employers, many=True)

        return Response({'employers': serializer.data})
    
    def post (self, request):
        name = request.data.get('name')
        email = request.data.get('email')
        password = request.data.get('password')

        enterprise_id = self.get_enterprise_id(request.user.id)
        signup_user = Authentication.signup(self, name=name, email=email, password=password, type_account='employer', company_id=enterprise_id)

        if isinstance(signup_user, User):
            return Response ({'success': True}, status=status.HTTP_201_CREATED)
        
        return Response({signup_user}, status=status.HTTP_400_BAD_REQUEST)
    
class EmployerDetail(base):
    permission_classes = [employersPermission]

    def get(self, request, employer_id):
        employer = self.get_employer(employer_id, request.user.id)

        serializer = EmployerSerializer(employer)

        return Response(serializer.data)
        
    def put(self, request, employer_id):
        groups = request.data.get('groups')

        employer = self.get_employer(employer_id, request.user.id)

        name = request.data.get('name') or employer.user.name
        email = request.data.get('email') or employer.user.email

        if email != employer.user.email and User.objects.filter(email=email).exists():
            raise APIException('Este email já está em uso.')
            
        User.objects.filter(id=employer.user.id).update(
            name=name,
            email=email
            )

        User_Group.objects.filter(user_id=employer.user.id).delete()

        if groups:
            groups = groups.split(',')

            for group_id in groups:
                self.get_group(group_id, employer.enterprise_id)

                User_Group.objects.create(
                    user_id=employer.user.id,
                    group_id=group_id
                )

        return Response({'sucess': True})
        
    
    def delete(self, request, employer_id):
        employer = self.get_employer(employer_id, request.user.id)

        check_if_owner = User.objects.filter(id=employer.user.id, is_owner=1).exists()

        if check_if_owner:
            raise APIException('Você não pode demitir o dono da empresa')
        
        employer.delete()

        User.objects.filter(id=employer.user.id).delete()

        return Response({'sucess': True})