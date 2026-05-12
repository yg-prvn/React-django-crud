#   Manual Create Admin.py file in my_django_app folder and add below code

from django.contrib import admin
from .models import Job, Application

admin.site.register(Job)
admin.site.register(Application)