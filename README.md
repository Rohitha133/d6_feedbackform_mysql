Feedback form project steps:
create project, create app
In the app create a file called forms.py
add app in settings.py
create a folder in the main project:
    templates>testapp>index.html
    static>css>style.css
Add these in settings.py

forms.py:
from django import forms
Create a class for the form with datatypes here 
class FeedbackForm(forms.Form)
Define methods with field names such as class_fieldname
with argument as self
These methods act as validators
In each class specify the required validation for forms
ex: iname=self.cleaned_data['name']
    if(len(iname)<4):
        raise forms.ValidationError('msg')
    return iname

Here the clean_iname and all other clean methods will be executed automatically when the form.is_valid is true in views.py file

views.py
from testapp.forms import <form defined in forms.py>
create a method
check submitted or not 
check form valid or not
create object of form
return render.........

index.html
check form submission status
display form

create url in urls.py and run server