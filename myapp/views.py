from django.shortcuts import render

def inicio(request):
    return render(request, 'myapp/index.html')