from django.urls import path

from . import views

urlpatterns = [
    path('register/', views.RegisterView.as_view(), name='register'),
    path('', views.LeaveListView.as_view(), name='leave-list'),
    path('new/', views.LeaveCreateView.as_view(), name='leave-create'),
    path('<int:pk>/', views.LeaveDetailView.as_view(), name='leave-detail'),
    path('<int:pk>/update/', views.LeaveUpdateView.as_view(), name='leave-update'),
    path('<int:pk>/delete/', views.LeaveDeleteView.as_view(), name='leave-delete'),
    path('<int:pk>/approve/', views.LeaveApproveView.as_view(), name='leave-approve'),
    path('<int:pk>/reject/', views.LeaveRejectView.as_view(), name='leave-reject'),
]
