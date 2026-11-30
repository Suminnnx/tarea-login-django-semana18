from django.urls import path
from . import views

urlpatterns = [
    path("",views.inicio,name="inicio"),
    path("perfil/",views.perfil,name="perfil"),
    path("panel/",views.panel,name="panel"),
    path("login/",views.login_view,name="login"),
    path("registro/",views.registro_view,name="registro"),
    path("logout/",views.logout_view,name="logout"),
]