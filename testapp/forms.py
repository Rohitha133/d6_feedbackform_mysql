from django import forms
from testapp.models import Feedback

class FeedbackForm(forms.ModelForm):
    name=forms.CharField()
    rollno=forms.IntegerField()
    email=forms.EmailField()
    feedback=forms.CharField(widget=forms.Textarea)
    class Meta:
        model=Feedback
        fields='__all__'
# explicit form validation     clean methods used
    def clean_name(self):
        print("Validating name field")
        iname=self.cleaned_data['name']
        if len(iname) < 4:
            raise forms.ValidationError('The minimum number of characters is 4')
        return iname

    def clean_rollno(self):
        print("Validating rollno field")
        irollno=self.cleaned_data['rollno']
        if irollno < 1:
            raise forms.ValidationError("Roll number can't be less than 1")
        return irollno

    def clean_email(self):
        print("Validating email field")
        iemail=self.cleaned_data['email']
        # if ~(iemail.endswith('@gmail.com')): because it is not Charfield
        if iemail[-10:]!='@gmail.com':
            raise forms.ValidationError("Only gmail accepted")
        return iemail

    def clean_feedback(self):
        print("Validating feedback field")
        ifb=self.cleaned_data['feedback']
        print(len(ifb))
        if ((len(ifb)<12) or (len(ifb)>80)):
            raise forms.ValidationError('Feedback must be between 12 to 80 characters')
        return ifb