from django.urls import path
from rest_framework import routers
from .views import *

router = routers.DefaultRouter

urlpatterns = [
    path('cities/', CityListCreateView.as_view(), name='city-list-create'),
    path('company_positions/', CompanyPositionListCreateView.as_view(), name='company-position-list-create'),
    path('offices/', OfficeListCreateView.as_view(), name='office-list-create'),
    path('vehicles/', VehicleListCreateView.as_view(), name='vehicle-list-create'),
    path('vehicle/create', VehicleCreateView.as_view(), name='vehicle-create'),
    path('vehicle/<int:pk>/show', VehicleDetailView.as_view(), name='vehicle-show'),
    path('search_vehicle/', VehicleSearchView.as_view(), name='vehicle-search'),
    path('vehicle_quotations/', VehicleQuotationListCreateView.as_view(), name='vehicle-quotations'),
    path('vehicle_quotation/create', VehicleQuotationListCreateView.as_view(), name='vehicle-quotation-create'),
    path('vehicle_quotation/<int:pk>/edit/', VehicleQuotationRetrieveUpdateDestroyView.as_view(), name='vehicle_quotation_update'),
    path('vehicle_quotation/<int:pk>/show/', VehicleQuotationDetailView.as_view(), name='vehicle_quotation_detail'),
    path('vehicle_quotations/vendor/<int:staffmember_id>/', VehicleQuotationByVendorView.as_view(), name='vehicle-quotation-by-vendor'),
]