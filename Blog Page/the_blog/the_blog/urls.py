from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

#urlpattern links to apps aand admin
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('my_blog.urls')),
    path('members/', include('members.urls'))
]

#urlpattern on media configuration

if settings.DEBUG:
    urlpatterns += static( settings.MEDIA_URL, document_root = settings.MEDIA_ROOT )