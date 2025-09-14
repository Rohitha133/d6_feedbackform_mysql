from django.shortcuts import render
from testapp.forms import FeedbackForm
# Create your views here.

def feedback_view(request):
    form=FeedbackForm()
    submitted=''
    name=''
    if request.method=='POST':
        form=FeedbackForm(request.POST)
        if form.is_valid():
            print("Form validation started")
            '''
            Displaying to console
            print("Name: ",form.cleaned_data['name'])
            print("Rollno: ",form.cleaned_data['rollno'])
            print("Email: ",form.cleaned_data['email'])
            print("Feedback: ",form.cleaned_data['feedback'])
            '''
            form.save(commit=True)
            print("Saved")
            submitted=True
            name=form.cleaned_data['name']
    return render(request,'testapp/index.html',{'form':form,'submitted':submitted,'name':name})