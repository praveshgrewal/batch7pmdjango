from . import views
from django.urls import path
urlpatterns = [
    
    path('',views.home,name = "hello world"),
    path('about/',views.about,name = "about page"),
    path('contact/',views.contact,name = "conatct page"),
    path('services/',views.services,name = "services page")
]
