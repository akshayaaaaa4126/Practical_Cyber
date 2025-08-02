from django import forms

class SubmissionForm(forms.Form):
    solution = forms.CharField(widget=forms.Textarea)