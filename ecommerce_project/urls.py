from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView


urlpatterns = [
    path('', RedirectView.as_view(pattern_name='product_list', permanent=False)),
    path('admin/', admin.site.urls),
    path('', include('django.contrib.auth.urls')),
    path('products/', include('products.urls')),
]