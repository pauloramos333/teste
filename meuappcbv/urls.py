from django.urls import path
from .views


urlpatterns = [    
    path('', views.ViacepFormView.as_view(), name='hello'),

]