from django.shortcuts import render, redirect

from .models import ShortURL

def home(request):

    short_url = None  

    if request.method == "POST":

        original = request.POST["url"]

        obj = ShortURL.objects.create(original_url=original)

        short_url = request.build_absolute_uri(obj.code)

    return render(request, "home.html", {"short_url": short_url})

def go(request, code):
    
    try:

        obj = ShortURL.objects.get(code=code)

        return redirect(obj.original_url)
    
    except ShortURL.DoesNotExist:
        
        return redirect('/')
