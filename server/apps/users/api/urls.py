from django.urls import path
from .views import *
from rest_framework_simplejwt.views import (
    TokenRefreshView,
)

urlpatterns = [
    path('', getRoutes),
    path('token/', MyTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('users/create/', UserCreateView.as_view(), name='create_user'),
    path('client/create/', ClientCreateView.as_view(), name='create_client'),
    path('staff_members/', StaffMemberListView.as_view(), name='staff_member_list'),
    path('staff_member/create/', StaffMemberCreateView.as_view(), name='create_staff_member'),
    path('staff_member/<int:pk>/edit', StaffMemberDetailView.as_view(), name='staff_member_detail'),
    path('client/<int:pk>/', ClientDetailView.as_view(), name='client_detail'),
]
