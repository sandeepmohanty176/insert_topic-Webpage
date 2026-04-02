from django.db import models

# Create your models here.
class Topic(models.Model):
    topic_no=models.IntegerField(unique=True,null=True)
    topic_name=models.CharField(max_length=50,primary_key=True)
    page_no=models.IntegerField(null=True)
class Webpage(models.Model):
    topic_name=models.ForeignKey(Topic,on_delete=models.CASCADE)
    name=models.CharField(max_length=50)
    url=models.URLField(unique=True)
    loc=models.CharField(max_length=20,default='BBSR')

class AccessRecord(models.Model):
    name=models.ForeignKey(Webpage,on_delete=models.CASCADE)
    author=models.CharField(max_length=30)
    date=models.DateField(auto_now=True)