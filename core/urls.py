from django.contrib import admin
from django.urls import path
from todo.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home_view , name='home'),

    path('studentlar/', studentlar_view, name='studentlar'),
    path('rejalar/', rejalar_view, name='rejalar'),
    path('bajarilmagan-rejalar/', bajarilmagan_rejalar_view, name='bajarilmagan_rejalar'),
    path('bitiruvchilar/', bitiruvchilar_view, name='bitiruvchilar'),
    path('studentlar/kattalar/', kattalar_view, name='kattalar'),
    path('bitiruvchilar/rejalari/', bitiruvchilar_rejalari_view, name='bitiruvchilar_rejalari'),
    path('talaba/<int:talaba_id>/rejalar/', talaba_rejalari_view, name='talaba_rejalari'),

    path('reja/delete/<int:reja_id>/', reja_delete_view, name='reja_delete'),
    path('reja/add/', reja_add_view, name='reja_add'),
]