# views
from django.shortcuts import render
from django.http import JsonResponse
import sqlite3

def Login(request, inuser, inpass):
    con = sqlite3.connect("E:\کارشناسی ارشد\شبکه های کامپیوتری\پروژه ها\Project13\Project13.db")
    cur = con.cursor()
    res = cur.execute("SELECT * FROM UserInfo WHERE Username = ? AND Password = ?", (inuser, inpass))
    row = res.fetchone()
    
    if row is not None:
        O = 'Authentication was successful'
    else:
        O = 'Either the password is wrong or the username is invalid, relogin by reloading the API'
    
    con.close()
    return JsonResponse({"Output": O})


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

# urls
from django.contrib import admin
from django.urls import path
import WAPI.views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('Login/<str:inuser>/<str:inpass>',WAPI.views.Login,name='Login')
]

# models
from django.db import models  # Nothing done here (not required for this project)