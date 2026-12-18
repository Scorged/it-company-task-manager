from django import forms
from django.contrib.auth.forms import UserCreationForm

from tasks.models import Task, Worker


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = '__all__'
        widgets = {
            'deadline': forms.DateInput(attrs={'type': 'date'}),
        }


class WorkerCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = Worker
        fields = UserCreationForm.Meta.fields + (
            'profile_image',
            'first_name',
            'last_name',
            'email',
            'position',
        )


class WorkerUpdateForm(forms.ModelForm):
    class Meta:
        model = Worker
        fields = (
            'profile_image', 'first_name', 'last_name', 'email', 'position'
        )


class WorkerProfileForm(forms.ModelForm):
    class Meta:
        model = Worker
        fields = ('first_name', 'last_name', 'profile_image')


class TaskSearchForm(forms.Form):
    name = forms.CharField(
        required=False,
        max_length=255,
        label='',
        widget=forms.TextInput(attrs={'placeholder': 'Search by task name'}),
    )


class WorkerSearchForm(forms.Form):
    name = forms.CharField(
        required=False,
        max_length=255,
        label='',
        widget=forms.TextInput(attrs={'placeholder': 'Search by worker name'}),
    )
