from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def property_list(request):
    """Display list of properties"""
    return render(request, 'property/property_list.html')

def property_detail(request, pk):
    """Display detail of a single property"""
    return render(request, 'property/property_detail.html', {'property_id': pk})
