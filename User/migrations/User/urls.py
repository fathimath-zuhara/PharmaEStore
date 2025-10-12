from django.urls import path
from User import views
app_name="User"
urlpatterns = [

    path('Myprofile/',views.Myprofile,name="Myprofile"),
    path('Logout/',views.logout,name="logout"),

    path('Editprofile/',views.Editprofile,name="Editprofile"),

    path('Changepassword/',views.Changepassword,name="Changepassword"),

    path('Complaint/',views.Complaint,name="Complaint"),
    
    path('deletecomplaint/<int:did>',views.deletecomplaint,name="deletecomplaint"),

    path('Homepage/',views.Homepage,name="Homepage"),

    path('Prescription/',views.Prescription,name="Prescription"),
    path('deleteprescription/<int:id>',views.deleteprescription,name="deleteprescription"),

    path('Feedback/',views.Feedback,name="Feedback"),
    path('deletefeedback/<int:id>',views.deletefeedback,name="deletefeedback"),

    path('Mybooking/',views.Mybooking,name="Mybooking"),
    path('ViewMymedicine/<int:id>',views.ViewMymedicine,name="ViewMymedicine"),

    path('cashondelivery/<int:id>',views.cashondelivery,name="cashondelivery"),
    path('payment/<int:id>',views.payment,name="payment"),
    path('loader/',views.loader,name="loader"),
    path('paymentsuc/',views.paymentsuc,name="paymentsuc"),

    path('ViewAdmin/',views.ViewAdmin,name="ViewAdmin"),
    path('Viewdeliveryboy/<int:bid>',views.Viewdeliveryboy,name="Viewdeliveryboy"),

    path('rating/',views.rating,name="rating"),  
    path('ajaxstar/',views.ajaxstar,name="ajaxstar"),
    path('starrating/',views.starrating,name="starrating"),

    path('paymentreceipt/<int:id>',views.paymentreceipt,name="paymentreceipt"),
    path('cancelbooking/<int:id>',views.cancelbooking,name="cancelbooking"),
    
]

