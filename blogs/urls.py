from django.urls import path
from . import views

urlpatterns = [
    path('', views.index ),
    path('create/', views.create_blog ),
    path('update/<int:id>/', views.update_blog),
    path('delete/<int:id>/',views.delete_blog),
    path ('about/',views.about_info_blog),
    path ('area/',views.area_blog),
    path('create_area/',views.create_area_blog),
    path('delete_area/<int:id>/',views.delete_area),
    path('update_area/<int:id>/',views.update_area),
    path('city/',views.city_blog),
    path('create_city',views.create_city_blog),
    path('delete_city/<int:id>/',views.delete_city),
    path('update_city/<int:id>/',views.update_city)



]
