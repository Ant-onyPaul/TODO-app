
from django.contrib import admin
from django.urls import path,include
from . import views
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    
    path('admin/', admin.site.urls),
    path('',views.signup),
    path('signup',views.signup),
    path('loginn/',views.loginn),
    path('todopage/',views.todo),
    path('edit_todo/<int:srno>',views.edit_todo,name='edit_todo'),
    path('delete_todo/<int:srno>',views.delete_todo),
    path('signout/',views.signout,name="signout"),
]+ static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)