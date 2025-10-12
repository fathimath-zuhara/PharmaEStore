from django.shortcuts import render,redirect
from DeliveryBoy.models import *
from Admin.models import *
from User.models import *
from Guest.models import *

# Create your views here.

def Myprofile(request):
    if "did" in request.session:
        deliveryboy=tbl_deliveryboy.objects.get(id=request.session['did'])
        return render(request,'DeliveryBoy/Myprofile.html',{'Deliveryboy':deliveryboy})
    else:
        return redirect("Guest:Login")
    
def Editprofile(request):
    if "did" in request.session:
        deliveryboy=tbl_deliveryboy.objects.get(id=request.session['did'])
        if request.method=="POST":
            deliveryboy.db_name=request.POST.get("txt_name")
            deliveryboy.db_email=request.POST.get("txt_email")
            deliveryboy.db_contact=request.POST.get("txt_contact")
            deliveryboy.db_address=request.POST.get("txt_address")
            deliveryboy.save()
            return redirect("DeliveryBoy:Myprofile")
        else:
            return render(request,'Deliveryboy/Editprofile.html',{'Deliveryboy':deliveryboy})
    else:
        return redirect("Guest:Login")
    
def Changepassword(request):
    if "did" in request.session:
        deliveryboy=tbl_deliveryboy.objects.get(id=request.session['did'])
        if request.method=="POST":
            if deliveryboy.db_password==request.POST.get("txt_current") :
                if request.POST.get("txt_new")==request.POST.get("txt_confirm") :
                    deliveryboy.db_password=request.POST.get("txt_confirm")
                    deliveryboy.save() 
                    return redirect("DeliveryBoy:Changepassword")
                else:  
                    return render(request,"Deliveryboy/Changepassword.html",{'msg':"Invalid confirm password"})
            else:  
                return render(request,"Deliveryboy/Changepassword.html",{'msg':"Invalid old password"})
        else:
            return render(request,'Deliveryboy/Changepassword.html')
    else:
        return redirect("Guest:Login")
    
    
def Homepage(request):
    if "did" in request.session:
        return render(request,'DeliveryBoy/Homepage.html')
    else:
        return redirect("Guest:Login")

def ViewOrders(request):
    if "did" in request.session:
        vieworders=tbl_booking.objects.filter(deliveryboy=request.session['did'])
        return render(request,'DeliveryBoy/ViewOrders.html',{'ViewOrders':vieworders})
    else:
        return redirect("Guest:Login")

def Viewmedicine(request,bid):
    if "did" in request.session:
        medicine=tbl_cart.objects.filter(booking=bid)
        return render(request,'DeliveryBoy\Viewmedicine.html',{'Viewmedicine':medicine})
    else:
        return redirect("Guest:Login")

def collected(request, cid):
    collect = tbl_booking.objects.get(id=cid)
    
    # Example condition: If booking_status is 3, set it to 4, otherwise set it to 8
    if collect.booking_status == 3:
        collect.booking_status = 4  # Collected
    else:
        collect.booking_status = 8 # Another status (e.g., pending collection)
    
    collect.save()
    return render(request, 'DeliveryBoy/ViewOrders.html', {'msg': "Collected"})




def Delivered(request,did):
    delivered=tbl_booking.objects.get(id=did)
    if delivered.booking_status == 4:
        delivered.booking_status = 5  
    else:
        delivered.booking_status = 9 
    
    delivered.save()
    return render(request,'DeliveryBoy\ViewOrders.html',{'msg':"Order Completed"})

def logout(request):
    del request.session["did"]
    return redirect("Guest:Login")


