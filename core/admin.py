from django.contrib import admin
from .models import Contact,Indeximg,propertyimg,Contactimg,propertydetailsimg
# Register your models here.
class ContactAdmin(admin.ModelAdmin):
    list_display = ['name','email','subject','message','contacted_at']
    readonly_fields = ['name','email','subject','message','contacted_at']
admin.site.register(Contact,ContactAdmin)
admin.site.register(Indeximg)
admin.site.register(propertyimg)
admin.site.register(Contactimg)
admin.site.register(propertydetailsimg)