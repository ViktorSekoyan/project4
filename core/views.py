from django.shortcuts import render
from .models import Contact,Indeximg,propertyimg,Contactimg,propertydetailsimg
# Create your views here.

def index(request):
    Index = Indeximg.objects.first()
    if request.method == 'POST':
        name=request.POST.get('name')
        email=request.POST.get('email')
        subject=request.POST.get('subject')
        message=request.POST.get('message')
        Contact.objects.create(
            name=name,
            email=email,
            subject=subject,
            message=message,
        )
        return render(request, 'sucess.html')
    return render(request, 'index.html',{
        'Index': Index,
    })

def contact(request):
    contact = Contactimg.objects.first()
    if request.method == 'POST':
        name=request.POST.get('name')
        email=request.POST.get('email')
        subject=request.POST.get('subject')
        message=request.POST.get('message')
        Contact.objects.create(
            name=name,
            email=email,
            subject=subject,
            message=message,
        )
        return render(request, 'sucess.html')
    return render(request, 'contact.html',{
        'Contact': contact,
    })

def properties(request):
    Property = propertyimg.objects.first()
    return render(request, 'properties.html',{
        'Property': Property,
    })

def property_details(request):
    propdet = propertydetailsimg.objects.first()
    return render(request, 'property-details.html',{
        'propdet': propdet
    })