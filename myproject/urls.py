
# urls.py
from myapp import admin, views
from django.contrib import admin
from django import views
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from myapp.api_views import (
    DatasetUploadViewSet, CollegeCutoffViewSet, CutoffRankViewSet,
    CollegeDataViewSet, SeatMatrixViewSet, SearchViewSet, PredictorViewSet,
    FeaturedCollegeViewSet, ContactQueryViewSet, AnalyticsViewSet
)
from myapp.models import CollegeCutoff
from myapp import views
# Create router and register viewsets
router = DefaultRouter()
router.register('dataset-uploads', DatasetUploadViewSet, basename='datasetupload')
router.register('college-cutoffs', CollegeCutoffViewSet, basename='collegecutoff')
router.register('cutoff-ranks', CutoffRankViewSet, basename='cutoffrank')
router.register('college-data', CollegeDataViewSet, basename='collegedata')
router.register('seat-matrix', SeatMatrixViewSet, basename='seatmatrix')
router.register('search', SearchViewSet, basename='search')
router.register('predictor', PredictorViewSet, basename='predictor')
router.register('featured-colleges', FeaturedCollegeViewSet, basename='featuredcollege')
router.register('contact-queries', ContactQueryViewSet, basename='contactquery')
router.register('analytics', AnalyticsViewSet, basename='analytics')

urlpatterns = [
    # API Routes
    path('api/', include(router.urls)),
    
    # Keep your existing HTML views
    path('', views.login_view, name='login'),
    path('about/', views.aboutus, name='aboutus'),
    path('contact/', views.contact_view, name='contact'),
    path('cutoff-analyzer/', views.cutoff_analyzer, name='cutoff_analyzer'),
    path('seat-matrix/', views.seat_matrix, name='seat_matrix'),
    path('predictor/', views.predictor_view, name='predictor'),
    path('second-round/', views.secondround, name='secondround'),
    path('third-round/', views.thirdround, name='thirdround'),
    path('request-otp/', views.request_otp, name='request_otp'),
    path('login/', views.home, name='home'),
    path('admin/', admin.site.urls),
]