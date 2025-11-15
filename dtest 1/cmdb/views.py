from django.shortcuts import HttpResponse
def index(request):
    return HttpResponse("HELLO,WORLD")

def cmdb(request):
    return HttpResponse("You're at the cmdb")

# Create your views here.
