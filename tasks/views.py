from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views import View
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, TemplateView
from django.contrib import messages
from django.urls import reverse_lazy
from django.db.models import Q
from datetime import date
from users.forms import GroupMemberForm
from .forms import GroupMemberForm
from datetime import date 

from users.models import Group, Membership
from .forms import TaskForm
from .models import Task


class HomeView(LoginRequiredMixin, TemplateView):
    template_name = 'home.html'




class TaskListView(LoginRequiredMixin, ListView):
    model = Task
    template_name = 'tasks/task_list.html'
    context_object_name = 'tasks'
    paginate_by = 10

    from datetime import date

    def get_queryset(self):
        status_filter = self.request.GET.get('status', '').lower()
        today = date.today()
        user = self.request.user

    # Get groups the user is a member of
        user_groups = Group.objects.filter(members__user=user)

    # Get tasks related to the user
        queryset = Task.objects.filter(
            Q(owner=user) |
            Q(assignee=user) |
            Q(group__admin=user) |
            Q(group__in=user_groups)
        ).distinct()

    # Apply status filter
        if status_filter == 'completed':
            queryset = queryset.filter(status='completed')
        elif status_filter == 'overdue':
            queryset = queryset.filter(status='ongoing', due_date__lt=today)
        elif status_filter == 'all':
            pass  # show everything
        else:  # ongoing or default
            queryset = queryset.filter(status='ongoing', due_date__gte=today)

        return queryset.order_by('due_date', '-created_at')

        

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['current_status_filter'] = self.request.GET.get('status', 'all')
        context['today'] = date.today()
        return context




class TaskCreateView(LoginRequiredMixin, CreateView):
    model = Task
    template_name = 'tasks/task_form.html'
    form_class = TaskForm
    success_url = reverse_lazy('task_list')

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['request_user'] = self.request.user
        group_id = self.kwargs.get('group_id')
        if group_id:
            try:
                group = Group.objects.get(id=group_id)
                kwargs['specific_group'] = group
            except Group.DoesNotExist:
                messages.error(self.request, "The specified group does not exist.")
        return kwargs

    def form_valid(self, form):
        form.instance.owner = self.request.user
        group_id = self.kwargs.get('group_id')
        if group_id:
            try:
                group = Group.objects.get(id=group_id)
                form.instance.group = group
                if not form.instance.assignee:
                    if Membership.objects.filter(group=group, user=self.request.user).exists():
                        form.instance.assignee = self.request.user
                    else:
                        messages.warning(self.request, "Task created for group but no assignee specified, or you are not a member of the group.")
            except Group.DoesNotExist:
                messages.error(self.request, "The specified group does not exist.")
                return redirect('task_list')

        messages.success(self.request, "Task created successfully.")
        response = super().form_valid(form)
        if group_id:
            return redirect('group_detail', pk=group_id)
        return response

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['page_title'] = 'Create New Task'
        context['group_id'] = self.kwargs.get('group_id', None)
        return context


class TaskUpdateView(LoginRequiredMixin, UpdateView):
    model = Task
    form_class = TaskForm
    template_name = 'tasks/task_form.html'

    def get_success_url(self):
        if self.object.group:
            return reverse_lazy('group_detail', kwargs={'id': self.object.group.id})
        return reverse_lazy('task_list')

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['request_user'] = self.request.user
        if self.object.group:
            kwargs['specific_group'] = self.object.group
        return kwargs

    def form_invalid(self, form):
        if 'due_date' in form.changed_data and self.object.status == 'overdue' and self.request.user != self.object.owner:
            messages.error(self.request, "You cannot change the due date of an overdue task unless you are the owner.")
        return super().form_invalid(form)

    def form_valid(self, form):
        messages.success(self.request, "Task updated successfully.")
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Update Task'
        context['button_text'] = 'Update'
        context['is_owner'] = self.request.user == self.object.owner
        return context


class TaskMarkCompleteView(LoginRequiredMixin, View):
    def post(self, request, pk):
        task = get_object_or_404(Task, pk=pk)
        is_owner = task.owner == request.user
        is_assignee = task.assignee == request.user
        is_admin = task.group and task.group.admin == request.user
        is_member = task.group and Membership.objects.filter(group=task.group, user=request.user).exists()

        if not (is_owner or is_assignee or is_admin or is_member):
            messages.error(request, "You do not have permission to complete this task.")
        elif task.status != 'completed':
            task.status = 'completed'
            task.save()
            messages.success(request, "Task marked as completed.")
        else:
            messages.warning(request, "Task is already marked as completed.")

        return redirect('task_list')



class TaskDeleteView(LoginRequiredMixin, DeleteView):
    model = Task
    template_name = 'tasks/task_confirm_delete.html'

    def get_success_url(self):
        task = self.object
        if task.group:
            return reverse_lazy('group_detail', kwargs={'pk': task.group.id})
        return reverse_lazy('task_list')

    def delete(self, request, *args, **kwargs):
        messages.success(request, "Task deleted successfully.")
        return super().delete(request, *args, **kwargs)


class TaskownerOrGroupAdminMixin(UserPassesTestMixin):
    def test_func(self):
        task = self.get_object()
        return task.owner == self.request.user or (task.group and task.group.admin == self.request.user)

    def handle_no_permission(self):
        messages.error(self.request, "You do not have permission to perform this action.")
        return redirect('task_list')

class GroupCreateView(LoginRequiredMixin, CreateView):
    model = Group
    fields = ['name']
    template_name = 'groups/group_form.html'
    success_url = reverse_lazy('group_list')

    def form_valid(self, form):
        form.instance.admin = self.request.user
        messages.success(self.request, "Group created successfully.")
        return super().form_valid(form)


class GroupAdminRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    def get_object(self):
        return get_object_or_404(Group, pk=self.kwargs['pk'])

    def test_func(self):
        group = self.get_object()
        return self.request.user == group.admin

    def handle_no_permission(self):
        messages.error(self.request, "You must be the group admin to perform this action.")
        return redirect('group_list')


class GroupListView(LoginRequiredMixin, ListView):
    model = Group
    template_name = 'groups/group_list.html'
    context_object_name = 'groups'

    def get_queryset(self):
        return Group.objects.filter(
            Q(admin=self.request.user) | Q(members__user=self.request.user)
        ).distinct().order_by('name')

class GroupDetailView(LoginRequiredMixin, View):
    def get(self, request, pk):
        group = get_object_or_404(Group, pk=pk)

        # Only allow if user is admin or member
        is_admin = group.admin == request.user
        is_member = Membership.objects.filter(group=group, user=request.user).exists()

        if not (is_admin or is_member):
            messages.error(request, "You don't have access to this group.")
            return redirect('group_list')

        # ✅ Get members as list from Membership model
        members = list(Membership.objects.filter(group=group))

        # ✅ Check if admin is missing from members
        if not any(m.user == group.admin for m in members):
            # Create a dummy object to represent the admin
            class DummyMember:
                def __init__(self, user):
                    self.user = user

            # ✅ Add admin at the top of the list
            members.insert(0, DummyMember(group.admin))

        # ✅ Load tasks
        tasks = group.tasks.all().order_by('-created_at')

        # ✅ Render to template
        return render(request, 'groups/group_detail.html', {
            'group': group,
            'members': members,
            'tasks': tasks,
            'is_admin': is_admin,
        })


class GroupMembersManageView(GroupAdminRequiredMixin, View):
    def get(self, request, pk):
        group = get_object_or_404(Group, pk=pk)
        form = GroupMemberForm()
        return render(request, 'groups/group_manage_members.html', {'form': form, 'group': group})

    def post(self, request, pk):
        group = get_object_or_404(Group, pk=pk)
        form = GroupMemberForm(request.POST, group=group)
        if form.is_valid():
            # Remove existing
            Membership.objects.filter(group=group).delete()

            # Add new
            for user in form.cleaned_data['member']:
                Membership.objects.create(group=group, user=user)

            messages.success(request, "Group members updated.")
            return redirect('group_detail', pk=group.id)

        return render(request, 'groups/group_manage_members.html', {'form': form, 'group': group})

class GroupEditView(GroupAdminRequiredMixin, UpdateView):
    model = Group
    fields = ['name']
    template_name = 'groups/group_form.html'  # ✅ reuse the same form template
    success_url = reverse_lazy('group_list')

    def form_valid(self, form):
        messages.success(self.request, "Group updated successfully.")
        return super().form_valid(form)

# class GroupDeleteView(GroupAdminRequiredMixin, DeleteView):
#     model = Group
#     template_name = 'groups/group_confirm_delete.html'
#     success_url = reverse_lazy('group_list')

#     def delete(self, request, *args, **kwargs):
#         messages.success(request, "Group deleted successfully.")
#         return super().delete(request, *args, **kwargs)

class GroupDeleteView(GroupAdminRequiredMixin, DeleteView):
    model = Group
    template_name = 'groups/group_confirm_delete.html'
    context_object_name = 'group' 
    success_url = reverse_lazy('group_list')

    def form_valid(self, form):
        messages.success(self.request, f'Group "(self.object.name)" deleted successfully.')
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['page_title'] = 'Delete Group'
        return context
        