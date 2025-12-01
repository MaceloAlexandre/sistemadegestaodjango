from django.urls import path

from companies.views.employers import Employers, EmployerDetail
from companies.views.permissions import PermissionDetail
from companies.views.groups import Groups, GroupDetail

urlpatterns = [
    path('employers', Employers.as_view()),
    path('employers/<int:employer_id>', EmployerDetail.as_view()),

    # Groups and Permissions Endpoints
    path('groups', Groups.as_view()),
    path('groups/<int:group_id>', GroupDetail.as_view()),
    path('permissions', PermissionDetail.as_view()),
]