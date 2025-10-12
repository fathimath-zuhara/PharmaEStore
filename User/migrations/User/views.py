from django.shortcuts import render,redirect
from User.models import *
from Guest.models import *
from Admin.models import *
from django.db.models import Sum
from django.http import JsonResponse
from datetime import datetime

# Create your views here.

def Myprofile(request):
    if "uid" in request.session:
        user=tbl_user.objects.get(id=request.session['uid'])
        return render(request,'User/Myprofile.html',{'User':user})
    else:
        return redirect("Guest:Login")
    
def Editprofile(request):
    if "uid" in request.session:
        user=tbl_user.objects.get(id=request.session['uid'])
        if request.method=="POST":
            user.user_name=request.POST.get("txt_name")
            user.user_email=request.POST.get("txt_email")
            user.user_contact=request.POST.get("txt_contact")
            user.user_address=request.POST.get("txt_address")
            user.save()
            return redirect("User:Myprofile")
        else:
            return render(request,'User/Editprofile.html',{'User':user})
    else:
        return redirect("Guest:Login")
    
def Changepassword(request):
    if "uid" in request.session:
        user=tbl_user.objects.get(id=request.session['uid'])
        if request.method=="POST":
            
            if user.user_password==request.POST.get("txt_current") :
                if request.POST.get("txt_new")==request.POST.get("txt_confirm") :
                    user.user_password=request.POST.get("txt_confirm")
                    user.save() 
                    return redirect("User:Changepassword")
                else:  
                    return render(request,"User/Changepassword.html",{'msg':"Invalid confirm password"})
            else:  
                return render(request,"User/Changepassword.html",{'msg':"Invalid old password"})
        else:
            return render(request,'User/Changepassword.html')
    else:
        return redirect("Guest:Login")
    
def Complaint(request):
    if "uid" in request.session:
        user=tbl_user.objects.get(id=request.session['uid'])
        complaint=tbl_complaint.objects.filter(user_id=request.session['uid'])
        if request.method=="POST":
            title=request.POST.get("txt_title") 
            content=request.POST.get("txt_content")
            tbl_complaint.objects.create(comp_title=title,comp_content=content,user_id=user)
            return redirect("User:Complaint")
        else:
            return render(request,'User/Complaint.html',{'Complaint':complaint})
    else:
        return redirect("Guest:Login")
    
def deletecomplaint(request,did):
    tbl_complaint.objects.get(id=did).delete()
    return redirect('User:Complaint')
    
def Homepage(request):
    if "uid" in request.session:
        user=tbl_user.objects.get(id=request.session['uid'])
        return render(request,'User/Homepage.html',{'User':user})
    else:
        return redirect("Guest:Login")


def Prescription(request):
    if "uid" in request.session:
        user=tbl_user.objects.get(id=request.session['uid'])
        prescription=tbl_prescription.objects.filter(user_id=request.session['uid'],prescription_status__lt=3)
        if request.method=="POST":
            file=request.FILES.get("txt_file") 
            tbl_prescription.objects.create(prescription_file=file,user=user)
            return redirect("User:Prescription")
        else:
            return render(request,'User/Prescription.html',{'Prescription':prescription})
    else:
        return redirect("Guest:Login")

    
def deleteprescription(request,id):
    tbl_prescription.objects.get(id=id).delete()
    return redirect('User:Prescription')

def Feedback(request):
    if "uid" in request.session:
        user=tbl_user.objects.get(id=request.session['uid'])
        feedback=tbl_feedback.objects.all()
        if request.method=="POST":
            content=request.POST.get("txt_content") 
            tbl_feedback.objects.create(fb_content=content,user=user)
            return redirect("User:Feedback")
        else:
            return render(request,'User/Feedback.html',{'Feedback':feedback})
    else:
        return redirect("Guest:Login")


def deletefeedback(request,id):
    tbl_feedback.objects.get(id=id).delete()
    return redirect('User:Feedback')


def Mybooking(request):
    if "uid" in request.session:
        mybooking=tbl_booking.objects.filter(prescription__user=request.session['uid'])
        return render(request,'User/Mybooking.html',{'Mybooking':mybooking})
    else:
        return redirect("Guest:Login")

def ViewMymedicine(request,id):
    viewmed=tbl_cart.objects.filter(booking=id)
    return render(request,'User/ViewMymedicine.html',{'ViewMymedicine':viewmed})
    
def payment(request,id):
    bk=tbl_booking.objects.get(id=id)
    amt=bk.booking_totalamount
    if request.method == "POST":
        bk.booking_status=2
        bk.save()
        return redirect("User:loader")
    else:
        return render(request,"User/Payment.html",{'amt':amt})

def loader(request):
    return render(request,"User/Loader.html")

def paymentsuc(request):
    return render(request,"User/Payment_suc.html")

def ViewAdmin(request):
    if "uid" in request.session:
        viewadmin=tb1_adminreg.objects.all()
        return render(request,'User/ViewAdmin.html',{'ViewAdmin':viewadmin})
    else:
        return redirect("Guest:Login")

def Viewdeliveryboy(request,bid):
    book=tbl_booking.objects.get(id=bid)
    
    return render(request,'User/Viewdeliveryboy.html',{'book':book})


def rating(request):
    parray=[1,2,3,4,5]

    # wdata=tbl_booking.objects.get(id=mid)
    
    counts=0
    counts=stardata=tbl_rating.objects.all().count()
    if counts>0:
        res=0
        stardata=tbl_rating.objects.all().order_by('-datetime')
        for i in stardata:
            res=res+i.rating_data
        avg=res//counts
        # print(avg)
        return render(request,"User/Rating.html",{'data':stardata,'ar':parray,'avg':avg,'count':counts})
    else:
         return render(request,"User/Rating.html")

def ajaxstar(request):
    parray=[1,2,3,4,5]
    rating_data=request.GET.get('rating_data')
    user=tbl_user.objects.get(id=request.session['uid'])
    rating_review=request.GET.get('rating_review')
    # pid=request.GET.get('pid')
    # wdata=tbl_booking.objects.get(id=pid)
    tbl_rating.objects.create(user_id=user,rating_review=rating_review,rating_data=rating_data)
    stardata=tbl_rating.objects.all().order_by('-datetime')
    return render(request,"User/AjaxRating.html",{'data':stardata,'ar':parray})

def starrating(request):
    r_len = 0
    five = four = three = two = one = 0
    # cdata = tbl_booking.objects.get(id=request.GET.get("pdt"))
    rate = tbl_rating.objects.all()
    ratecount = tbl_rating.objects.all().count()
    for i in rate:
        if int(i.rating_data) == 5:
            five = five + 1
        elif int(i.rating_data) == 4:
            four = four + 1
        elif int(i.rating_data) == 3:
            three = three + 1
        elif int(i.rating_data) == 2:
            two = two + 1
        elif int(i.rating_data) == 1:
            one = one + 1
        else:
            five = four = three = two = one = 0
        # print(i.rating_data)
        # r_len = r_len + int(i.rating_data)
    # rlen = r_len // 5
    # print(rlen)
    result = {"five":five,"four":four,"three":three,"two":two,"one":one,"total_review":ratecount}
    return JsonResponse(result)

def cashondelivery(request,id):
    bk=tbl_booking.objects.get(id=id)
    bk.booking_status=7
    bk.save()
    return redirect("User:Mybooking")

def paymentreceipt(request,id):
        
        medicine=tbl_cart.objects.filter(booking=id)
        book=tbl_booking.objects.filter(id=id)
        return render(request,'User\Paymentreceipt.html',{"paymentreceipt":medicine,'book':book})
    
def logout(request):
    del request.session["uid"]
    return redirect("Guest:Login")

def cancelbooking(request, id):
    bk = tbl_booking.objects.get(id=id)
    bk.booking_status=10
    bk.save()
    return redirect("User:Mybooking")