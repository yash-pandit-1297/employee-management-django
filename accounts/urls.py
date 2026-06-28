from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.login_user, name="login_user"),
    path('logout', views.logout_user, name="logout_user"),
    path('signup', views.signup, name="signup"),
    path('ems/', include('employee.urls')),
]