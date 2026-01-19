from django.shortcuts import render

def todohomepage(request):
    return render(request, 'Home.html')