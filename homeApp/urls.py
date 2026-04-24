from django.urls import path
from . import views

urlpatterns = [
   path("" ,views.index ,name="index"),
   path('help/' ,views.help_func ,name="help_func"),
   path('support/' ,views.support_func ,name="support_func"),
   path('contact_us/' , views.contact_us_func ,name="contact_us_func"),
   path('shop/' , views.shop_func , name='shop_func'),
   path('product_details/<int:product_id>/',views.product_details_func ,name='product_details_func'),
   path('product_details/',views.product_details_func ,name='product_details_func'),
   path('best_seller/',views.best_seller_func ,name='best_seller_func'),
   path('cart/' , views.cart_func ,name='cart_func'),
   path('cart/checkout/' , views.checkout_func ,name='checkout_func'),
   path('add-product/' , views.add_product_func ,name='add_product_func'),
   path('404/', views.custom_404_view, name='custom_404'),
   path('forget-password/', views.forget_password_func, name='forget_password_func'),
]