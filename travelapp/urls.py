from django.urls import path
from travelapp import views

urlpatterns=[
    path('index/',views.index,name="index"),
    path('category/',views.category,name="category"),
    path('save_category/',views.save_category,name="save_category"),
    path('display_category/',views.display_category,name="display_category"),
    path('edit_category/<int:t_id>/',views.edit_category,name="edit_category"),
    path('update_category/<int:trp_id>/',views.update_category,name="update_category"),
    path('delete_category/<int:trip_id>/',views.delete_category,name="delete_category"),

    path('admin_login/',views.admin_login,name="admin_login"),
    path('admin_login_page/',views.admin_login_page,name="admin_login_page"),
    path('admin_logout/',views.admin_logout,name="admin_logout"),
]