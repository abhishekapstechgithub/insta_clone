from django.contrib import admin
from django.urls import path
from instagram.views import home, signup, login_page, logout_page

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('signup/', signup, name='signup'),
    path('login/', login_page, name='login'),
    path('logout/', logout_page, name='logout'),
]
