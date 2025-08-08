from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView, View
from django.urls import reverse_lazy
from django.shortcuts import redirect, get_object_or_404, render
from django.contrib import messages
from .models import LeaveRequest

from .forms import LeaveRequestForm, UserRegisterForm
from django.views import View

class RegisterView(View):
	def get(self, request):
		if request.user.is_authenticated:
			return redirect('leave-list')
		form = UserRegisterForm()
		return render(request, 'registration/register.html', {'form': form})

	def post(self, request):
		form = UserRegisterForm(request.POST)
		if form.is_valid():
			user = form.save(commit=False)
			user.is_active = True
			user.save()
			messages.success(request, 'Registration successful! You can now log in.')
			return redirect('login')
		messages.error(request, 'Registration failed. Please correct the errors below.')
		return render(request, 'registration/register.html', {'form': form})

class LeaveListView(LoginRequiredMixin, ListView):
	model = LeaveRequest
	template_name = 'leaves/leave_list.html'
	context_object_name = 'leaves'

	def get_queryset(self):
		user = self.request.user
		if user.is_superuser or user.is_staff:
			return LeaveRequest.objects.all().order_by('-created_at')
		return LeaveRequest.objects.filter(employee=user).order_by('-created_at')

class LeaveDetailView(LoginRequiredMixin, UserPassesTestMixin, DetailView):
	model = LeaveRequest
	template_name = 'leaves/leave_detail.html'

	def test_func(self):
		leave = self.get_object()
		user = self.request.user
		return user.is_superuser or user.is_staff or leave.employee == user

class LeaveCreateView(LoginRequiredMixin, CreateView):
	model = LeaveRequest
	form_class = LeaveRequestForm
	template_name = 'leaves/leave_form.html'
	success_url = reverse_lazy('leave-list')

	def form_valid(self, form):
		form.instance.employee = self.request.user
		return super().form_valid(form)

class LeaveUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
	model = LeaveRequest
	form_class = LeaveRequestForm
	template_name = 'leaves/leave_form.html'
	success_url = reverse_lazy('leave-list')

	def test_func(self):
		leave = self.get_object()
		return leave.employee == self.request.user

class LeaveDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
	model = LeaveRequest
	template_name = 'leaves/leave_confirm_delete.html'
	success_url = reverse_lazy('leave-list')

	def test_func(self):
		leave = self.get_object()
		user = self.request.user
		return user.is_superuser or leave.employee == user

class LeaveApproveView(LoginRequiredMixin, UserPassesTestMixin, View):
	def post(self, request, pk):
		leave = get_object_or_404(LeaveRequest, pk=pk)
		leave.status = 'approved'
		leave.save()
		messages.success(request, 'Leave request approved.')
		return redirect('leave-detail', pk=pk)

	def test_func(self):
		return self.request.user.is_superuser or self.request.user.is_staff

	def get(self, request, pk):
		return self.post(request, pk)

class LeaveRejectView(LoginRequiredMixin, UserPassesTestMixin, View):
	def post(self, request, pk):
		leave = get_object_or_404(LeaveRequest, pk=pk)
		leave.status = 'rejected'
		leave.save()
		messages.success(request, 'Leave request rejected.')
		return redirect('leave-detail', pk=pk)

	def test_func(self):
		return self.request.user.is_superuser or self.request.user.is_staff

	def get(self, request, pk):
		return self.post(request, pk)
