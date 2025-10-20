from django.urls import path
from . import views
urlpatterns = [
    path('', views.index),
    path('maqola/<int:pk>', views.maqola, name = 'maqola')
]
