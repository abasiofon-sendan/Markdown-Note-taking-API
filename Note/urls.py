from django.urls import path
from .views import NoteListCreateView


urlpatterns = [
    path('notes/', NoteListCreateView.as_view(), name='note-list-create'),
    path('notes/<int:pk>/', NoteListCreateView.as_view(), name='note-detail'),
    
]