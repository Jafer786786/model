from django.shortcuts import render
from django.http import HttpResponse

from django.shortcuts import render
# Create your views here.
def page1(request):
    return HttpResponse("This is the first page of breaking news.")

def page1(request):
    return render(request, 'page1.html')