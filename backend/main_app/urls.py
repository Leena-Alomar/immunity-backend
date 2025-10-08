from django.urls import path
from .views import Home
from .views import LoginView
from .views import CreateUserView

urlpatterns = [
    path('', Home.as_view(), name='home'),
    path('users/signup/', CreateUserView.as_view(), name='signup'),
    path('users/login/', LoginView.as_view(), name='login'),
]
