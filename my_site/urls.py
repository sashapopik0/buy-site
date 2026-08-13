from django.contrib import admin
from django.urls import path
from .views import index_page, buy_item, get_item, success_page, cancel_page

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', index_page, name="index_page", ),
    path('buy/<int:item_id>/', buy_item, name="buy_item"),
    path('item/<int:item_id>/', get_item, name="get_item"),
    path('success/', success_page, name="success_page"),
    path('cancel/', cancel_page, name="cancel_page"),
]