from django.contrib import admin
from django.urls import path, include
from base.views import (task_view, specific_task_view,
                        create_task_view,
                        delete_task_view,
                        edit_task_view)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
    path('', task_view, name='task'),
    path('task/<int:task_id>', specific_task_view, name='task'),
    path('create_task/', create_task_view, name="create_task"),
    path('delete_task/<int:task_id>', delete_task_view, name='delete_task'),
    path('edit_task/<int:task_id>', edit_task_view, name='edit_task'),

    path("apis/", include("api.urls"))



]
