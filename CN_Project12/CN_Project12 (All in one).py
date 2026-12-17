# views
from django.shortcuts import render
from geographiclib.geodesic import Geodesic
from django.http import JsonResponse

def TrianglePerimeter(request, lat1, lon1, lat2, lon2, lat3, lon3):
    D1 = Geodesic.WGS84.Inverse(lat1, lon1, lat2, lon2)['s12']
    D2 = Geodesic.WGS84.Inverse(lat1, lon1, lat3, lon3)['s12']
    D3 = Geodesic.WGS84.Inverse(lat2, lon2, lat3, lon3)['s12']
    P = D1 + D2 + D3
    return JsonResponse({'P': D1 + D2 + D3})

# =============================================================================
# settings
# ...
INSTALLED_APPS = [
    'WAPI',
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
]
# ....

# =============================================================================
# urls
from django.contrib import admin
from django.urls import path
import WAPI.views
from django.urls import path, register_converter

class FloatConverter:
    regex = r'-?\d+\.?\d*'  # Defining a class for "float", seems there is no such thing in django  

    def to_python(self, value):
        return float(value)

    def to_url(self, value):
        return str(value)

register_converter(FloatConverter, 'float')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('TrianglePerimeter/<float:lat1>/<float:lon1>/<float:lat2>/<float:lon2>/<float:lat3>/<float:lon3>',WAPI.views.TrianglePerimeter,name='TrianglePerimeter'),
]

# =============================================================================
# models
from django.db import models  # Nothing done here (not required for this project)













