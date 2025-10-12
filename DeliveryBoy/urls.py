from django.urls import path
from DeliveryBoy import views
app_name="DeliveryBoy"
urlpatterns = [
    
    path('Myprofile/',views.Myprofile,name="Myprofile"),
    path('Logout/',views.logout,name="logout"),

    path('Editprofile/',views.Editprofile,name="Editprofile"),

    path('Changepassword/',views.Changepassword,name="Changepassword"),
    
    path('Homepage/',views.Homepage,name="Homepage"),

    path('ViewOrders/',views.ViewOrders,name="ViewOrders"),
    path('Viewmedicine/<int:bid>',views.Viewmedicine,name="Viewmedicine"),

    path('collected/<int:cid>',views.collected,name="collected"),
    # path('Outof/<int:oid>',views.Outof,name="Outof"),

    path('Delivered/<int:did>',views.Delivered,name="Delivered"),
    # path('PaymentReceived/<int:did>',views.PaymentReceived,name="PaymentReceived"),



]