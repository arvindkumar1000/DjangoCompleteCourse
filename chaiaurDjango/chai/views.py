from django.shortcuts import render
from .models import chaiVarity
# Create your views here.

def all_chai(request):
    chais = chaiVarity.objects.all()
    return render(request, 'chai/all_chai.html',{'chais':chais})