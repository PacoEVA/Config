
from django.contrib import admin
from django.urls import path, include


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('erp.urls')),
]

handler404 = 'erp.views.handler404'
handler500 = 'erp.views.handler500'

