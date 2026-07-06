from django.shortcuts import render
from django.http import HttpResponse, FileResponse
from django.conf import settings
import os
from django.core.files.storage import FileSystemStorage
from django.views.decorators.csrf import csrf_exempt
from .models import File

@csrf_exempt
def upload_photo(request):
    if request.method == "POST":
        if 'file' not in request.FILES:
            return HttpResponse("No file uploaded.")

        image = request.FILES['file']

        File.objects.create(file=image)
        
        return HttpResponse("File uploaded successfully.")
    
@csrf_exempt
def upload(request):
    if request.method == 'POST':
        if 'file' not in request.FILES:
            return HttpResponse("No file uploaded.")

        image = request.FILES['file']

        upload_dir = os.path.join(settings.BASE_DIR, "uploads")
        os.makedirs(upload_dir, exist_ok=True)

        fs = FileSystemStorage(location=upload_dir)
        fs.save(image.name, image)

        return HttpResponse("File uploaded successfully.")


def download(request, filename):
    upload_dir = os.path.join(settings.BASE_DIR, "uploads")
    fs = FileSystemStorage(location=upload_dir)

    if not fs.exists(filename):
        return HttpResponse("File not found.")

    file_path = fs.path(filename)
    response = FileResponse(open(file_path, 'rb'), as_attachment=True, filename=filename)
    print(response)
    return response

def delete(request, filename):
    upload_dir = os.path.join(settings.BASE_DIR, "uploads")
    fs = FileSystemStorage(location=upload_dir)

    if not fs.exists(filename):
        return HttpResponse("File not found.")

    fs.delete(filename)
    return HttpResponse("File deleted successfully.")
