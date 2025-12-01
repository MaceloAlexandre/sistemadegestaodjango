from rest_framework.views import APIView

from rest_framework.exceptions import APIException

from companies.models import Enterprise, Employer

from accounts.models import User_Group, Group_Permission

class base(APIView):
    def get_enterprise_user(self, user_id) -> None:
        enterprise = {
            "is_owner": False,
            "permissions": []
        }

        enterprise["is_owner"] = Enterprise.objects.filter(user_id=user_id).exists()

        if enterprise["is_owner"]:
            return enterprise
        
        employer = Employer.objects.filter(user_id=user_id).first()
        if not employer:
            raise APIException('Usuário não pertence a nenhuma empresa.')
        
        groups = User_Group.objects.filter(user_id=user_id).all()

        for g in groups:
            group = g.group
            permissions = Group_Permission.objects.filter(group_id=group.id).all()

            for p in permissions:
                enterprise["permissions"].append({
                    'id': p.permission.id,
                    'label': p.permission.name,
                    'codename': p.permission.codename
                })

        return enterprise