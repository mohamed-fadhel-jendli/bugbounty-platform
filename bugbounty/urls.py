from django.contrib import admin
from django.urls import path, include
from django.views.defaults import page_not_found, server_error

handler404 = 'core.views.custom_page_not_found'
handler500 = 'core.views.custom_server_error'

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('core.urls')),
    path('users/', include('users.urls')),
]