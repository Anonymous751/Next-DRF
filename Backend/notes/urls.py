from django.urls import path
from .views import NotesView

urlpatterns = [
    path('list/', NotesView.as_view(), name='list-notes'),           # GET all notes
    path('create-notes/', NotesView.as_view(), name='create-note'),        # POST create note
    path('<int:note_id>/', NotesView.as_view(), name='note-detail'), # GET, PUT, DELETE single note
]
