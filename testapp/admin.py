from django.contrib import admin
from testapp.models import Feedback

class FeedbackAdmin(admin.ModelAdmin):
    list_display = ['name','rollno','email','feedback']
admin.site.register(Feedback,FeedbackAdmin)