from django.urls import path
from . import views

urlpatterns = [
    path('GetCreatePage/', views.GetCreatePage, name='GetCreatePage'),
    path('CreatePage/', views.CreatePage, name='CreatePage'),

    path('GetShowUniversity/', views.GetShowUniversity, name='GetShowUniversity'),
    path('ShowUniversity/', views.ShowUniversity, name='ShowUniversity'),

    path('GetSearchPage/', views.GetSearchPage, name='GetSearchPage'),
    path('SearchPage/', views.SearchPage, name='SearchPage'),

    path('GetUpdatePage/', views.GetUpdatePage, name='GetUpdatePage'),
    path('ShowUpdateData/', views.ShowUpdateData, name='ShowUpdateData'),
    path('UpdatePagePage/',views.UpdatePagePage, name='UpdatePagePage'),

    path('DeletePage/<int:uid>', views.DeletePage, name='DeletePage'),
]