from django.urls import path
from . import views

urlpatterns = [
    
    path('login/', views.pagina_login, name='login'), 

    path('dashboard/', views.pagina_dashboard, name='dashboard'),

    path('', views.pagina_login, name='root'),

    path('register/', views.pagina_registro, name='register'),
]