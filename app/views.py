from django.shortcuts import render
from django.http import HttpResponse
from app.forms import *

# Create your views here.
def insert_topic(request):
    ETFO=TopicModelFrom()
    d={'ETFO':ETFO}
    if request.method=='POST':
        TMFO=TopicModelFrom(request.POST)
        if TMFO.is_valid():
            TMFO.save()
            return HttpResponse('created')
        else:
            return HttpResponse('Invalid')
    return render(request,'insert_topic.html',d)