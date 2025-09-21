from django.urls import path
from .views import notes, create_note, change_status


urlpatterns = [
    path('', notes, name='notes'),
    path('create/', create_note, name='create_note'),
    path('change_status', change_status, name="change_status")
]