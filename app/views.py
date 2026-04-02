from django.shortcuts import render
from app.models import *
from django.http import HttpResponse
from django.db.models import Q

# Create your views here.
def insert_topic(request):
    TO=input('enter topic name:')
    TCTO=Topic.objects.get_or_create(topic_name=TO)
    if TCTO[1]:
        return HttpResponse('Topic is created')
    else:
        return HttpResponse('Topic is already there')
    


def insert_webpage(request):
    print('Avilale Topics are:')
    for av in Topic.objects.all():
        print(av.topic_name)
    tn=input('enter topic name:')
    LTO=Topic.objects.filter(topic_name=tn)
    if LTO:
        STO=LTO[0]
        na=input('enter name')
        ur=input('enter url')
        TWO=Webpage.objects.get_or_create(topic_name=STO,name=na,url=ur)
        if TWO[1]:
            qlwo=Webpage.objects.all()
            d={'qlwo':qlwo}
            return render(request,'display_webpage.html',d)
        else:
            return HttpResponse('webpage already exited')
    else:
        return HttpResponse('Topic not present in parent table')
    

def insert_AccessRecord(request):
    pass

def display_topic(request):
    qlto=Topic.objects.all()
    d={'qlto':qlto}
    return render(request,'display_topic.html',d)

def display_webpage(request):
    qlwo=Webpage.objects.all()
    qlwo=Webpage.objects.filter(name__startswith='A')
    qlwo=Webpage.objects.filter(name__endswith='A')
    qlwo=Webpage.objects.filter(url__endswith='in')
    qlwo=Webpage.objects.filter(name__regex='d\w+')
    qlwo=Webpage.objects.filter(Q(topic_name='cricket') | Q(url__endswith='in'))
    d={'qlwo':qlwo}
    return  render(request,'display_webpage.html',d)

def update_webpage(request):
    # Webpage.objects.filter(name='pikul').update(url='https://pikul.in')
    # Webpage.objects.filter(topic_name='cricket').update(name='Avyaana')
    # Webpage.objects.filter(name='amit').update(topic_name='badminton')
    # Webpage.objects.update_or_create(topic_name='cricket',defaults={'name':'Chirag'}) #this will give an error because we have 2 cricket object is present update_or_create method can only update 1 row at a time because it internaly use get() method 


    d={'qlwo':Webpage.objects.all()}
    return render(request,'display_webpage.html',d)