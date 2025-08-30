
from django.contrib import admin
from django.urls import path
from estudiantes import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path("",views.home,name="home"),
    path("colegio/",views.colegio,name="colegio"),

]
