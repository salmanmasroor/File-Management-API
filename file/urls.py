from django.urls import path
from .views import upload,download,delete,upload_photo

urlpatterns = [
    path('upload_photo/', upload_photo, name='upload_photo'),
    path('upload/',upload, name='upload'),
    path('download/<str:filename>/', download, name='download'),
    path('delete/<str:filename>/', delete, name='delete'),
]