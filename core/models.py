from django.db import models
from django.utils import timezone

# Create your models here.
class Contact(models.Model):
    name = models.CharField(max_length=50)
    email = models.EmailField()
    subject = models.CharField(max_length=100)
    message = models.TextField()
    contacted_at = models.DateTimeField(default=timezone.localtime)

    def __str__(self):
        return 'Contactform'
    
class Indeximg(models.Model):
    featured = models.ImageField(upload_to='Indeximg/')
    info1 = models.ImageField(upload_to='Indeximg/')
    info2 = models.ImageField(upload_to='Indeximg/')
    info3 = models.ImageField(upload_to='Indeximg/')
    info4 = models.ImageField(upload_to='Indeximg/')
    video = models.ImageField(upload_to='Indeximg/')
    deal1 = models.ImageField(upload_to='Indeximg/')
    deal2 = models.ImageField(upload_to='Indeximg/')
    deal3 = models.ImageField(upload_to='Indeximg/')
    property1 = models.ImageField(upload_to='Indeximg/')
    property2 = models.ImageField(upload_to='Indeximg/')
    property3 = models.ImageField(upload_to='Indeximg/')
    property4 = models.ImageField(upload_to='Indeximg/')
    property5 = models.ImageField(upload_to='Indeximg/')
    property6 = models.ImageField(upload_to='Indeximg/')
    phone = models.ImageField(upload_to='Indeximg/')
    email = models.ImageField(upload_to='Indeximg/')

    def __str__(self):
        return 'Indeximg'
    
class propertyimg(models.Model):
    property1 = models.ImageField(upload_to='propertyimg/')
    property2 = models.ImageField(upload_to='propertyimg/')
    property3 = models.ImageField(upload_to='propertyimg/')
    property4 = models.ImageField(upload_to='propertyimg/')
    property5 = models.ImageField(upload_to='propertyimg/')
    property6 = models.ImageField(upload_to='propertyimg/')
    property7 = models.ImageField(upload_to='propertyimg/')
    property8 = models.ImageField(upload_to='propertyimg/')
    property9 = models.ImageField(upload_to='propertyimg/')

    def __str__(self):
        return 'propertyimg'
    
class Contactimg(models.Model):
    phone = models.ImageField(upload_to='Contactimg/')
    email = models.ImageField(upload_to='Contactimg/')

    def __str__(self):
        return 'Contactimg'
    
class propertydetailsimg(models.Model):
    singleproperty = models.ImageField(upload_to='propertydetailsimg/')
    icon1 = models.ImageField(upload_to='propertydetailsimg/')
    icon2 = models.ImageField(upload_to='propertydetailsimg/')
    icon3 = models.ImageField(upload_to='propertydetailsimg/')
    icon4 = models.ImageField(upload_to='propertydetailsimg/')
    deal1 = models.ImageField(upload_to='propertydetailsimg/')
    deal2 = models.ImageField(upload_to='propertydetailsimg/')
    deal3 = models.ImageField(upload_to='propertydetailsimg/')


    def __str__(self):
        return 'propertydetailsimg'