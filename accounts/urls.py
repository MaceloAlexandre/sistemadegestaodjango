from accounts.views import signin 
from accounts.views import signup 
from accounts.views import user

from django.urls import path

urlpatterns = [
    path('signin', signin.Signin.as_view(), name='signin'),
    path('signup', signup.Signup.as_view(), name='signup'),
    path('user', user.GetUser.as_view(), name='user'),
]