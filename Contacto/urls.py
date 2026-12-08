from django.urls import path
from Contacto import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.contacto_list, name='contacto_list'),
    path('new/', views.create_contacto, name='create_contacto'),
    path('update/<int:pk>/', views.update_contacto, name='update_contacto'),
    path('delete/<int:pk>/', views.delete_contacto, name='delete_contacto'),
    path('pdf/', views.generar_pdf_contacto, name='generar_pdf_contacto'),

    #Rutas para login
    path('login/', auth_views.LoginView.as_view(), name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('register/', views.register, name='register')
]