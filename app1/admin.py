from django.contrib import admin
from app1.models import hod_model,faculty_model
class hod_admin(admin.ModelAdmin):
    list_display=["name","dept","email","mobile"]
admin.site.register(hod_model,hod_admin)

class faculty_admin(admin.ModelAdmin):
    list_display=["name","dept","subject","email","mobile"]
admin.site.register(faculty_model,faculty_admin)

