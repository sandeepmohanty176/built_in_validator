from django.db import models
from django.core.validators import RegexValidator
from django.forms import ValidationError

# Create your models here.

def validate_for_k(value):
    if value[0].lower()=='k':
        raise ValidationError('name starts with k')

class Topic(models.Model):
    topic_name=models.CharField(max_length=100,primary_key=True)
    name=models.CharField(max_length=100,validators=[validate_for_k])
    email=models.EmailField()
    mob=models.CharField(max_length=10,validators=[RegexValidator(r'[6-9]\d{9}')]) #this is built-in validators