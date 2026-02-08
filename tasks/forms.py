from django import forms
from .models import Task
from users.models import Group, Membership
from django.contrib.auth import get_user_model

User = get_user_model()

class TaskForm(forms.ModelForm):
    assignee = forms.ModelChoiceField(
        queryset=User.objects.all().order_by('username'),
        required=False,
        empty_label="Unassigned",
        widget=forms.Select(attrs={'class': 'form-select', 'placeholder': 'Select Assignee'})
    )

    group = forms.ModelChoiceField(
        queryset=Group.objects.all().order_by('name'),
        required=False,
        empty_label="Personal Task",
        widget=forms.Select(attrs={'class': 'form-select', 'placeholder': 'Select Group'})
    )

    due_date = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={
            'class': 'form-control',
            'type': 'date',
            'placeholder': 'Select Due Date'
        }),
        help_text="Optional: Set a due date for the task."
    )

    class Meta:
        model = Task
        fields = ['title', 'description', 'assignee', 'group', 'due_date', 'status']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Task Title'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Task Description'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
        }
        labels = {
            'title': 'Task Title',
            'description': 'Task Description',
            'assignee': 'Assign To',
            'group': 'Task Group',
            'due_date': 'Due Date',
            'status': 'Status'
        }

    def __init__(self, *args, **kwargs):
        self.request_user = kwargs.pop('request_user', None)
        self.specific_group = kwargs.pop('specific_group', None)
        super().__init__(*args, **kwargs)

        # 🟢 Fix: 'group_id__in' instead of 'id_in'
        if self.request_user:
            user_groups_as_member_ids = Membership.objects.filter(
                user=self.request_user
            ).values_list('group_id', flat=True)

            user_groups_as_admin_ids = Group.objects.filter(
                admin=self.request_user
            ).values_list('id', flat=True)

            allowed_group_ids = list(set(user_groups_as_member_ids) | set(user_groups_as_admin_ids))
            self.fields['group'].queryset = Group.objects.filter(id__in=allowed_group_ids).order_by('name')

        # Specific group selected (e.g., create/for_group/<uuid>)
        if self.specific_group:
            self.fields['group'].initial = self.specific_group
            self.fields['group'].widget.attrs['disabled'] = 'disabled'

            group_member_ids = Membership.objects.filter(
                group=self.specific_group
            ).values_list('user_id', flat=True)

            self.fields['assignee'].queryset = User.objects.filter(id__in=group_member_ids).order_by('username')

        # Editing existing task with a group
        elif self.instance.pk and self.instance.group:
            group_member_ids = Membership.objects.filter(
                group=self.instance.group
            ).values_list('user_id', flat=True)

            self.fields['assignee'].queryset = User.objects.filter(id__in=group_member_ids).order_by('username')

        else:
            self.fields['assignee'].queryset = User.objects.all().order_by('username')

class GroupMemberForm(forms.Form):
    member = forms.ModelMultipleChoiceField(
        queryset=User.objects.all().order_by('username'),
        widget=forms.CheckboxSelectMultiple(attrs={'class': 'form-check-input'}),
        required=False,
        help_text="Select members to add/remove from the group."
    )

    def __init__(self, *args, **kwargs):
        group = kwargs.pop('group', None)
        super().__init__(*args, **kwargs)

        if group:
            self.fields['member'].initial = group.members.all()
            if group.admin:
                self.fields['member'].queryset = User.objects.exclude(id=group.admin.id)



class TaskStatusForm(forms.ModelForm):

    class Meta:
        model = Task
        fields = ['status']
        widgets = {
            'status': forms.Select(attrs={'class': 'form-select'}),
        }

        labels = {
            'status': 'Update Status'
        }

class GroupMembershipForm(forms.Form):
    members = forms.ModelMultipleChoiceField(
        queryset=User.objects.all(),
        widget=forms.CheckboxSelectMultiple,
        required=False,
        label="Group Members",
        help_text="Select users to add/remove from the group."
    )

def __init__(self, *args, **kwargs):
    self.group = kwargs.pop('group', None)
    super()._init_(*args, **kwargs)

    if self.group:
        current_members = self.group.members.values_list('user', flat=True)
        self.fields['members'].initial = list(current_members)
        
        self.fields['members'].queryset = User.objects.exclude(
            id=self.group.admin.id # Exclude the group admin from being selected as a member
        ).order_by('username')