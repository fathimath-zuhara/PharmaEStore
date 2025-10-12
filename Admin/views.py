from django.shortcuts import render,redirect
from datetime import datetime
from Admin.models import *
from Guest.models import *
from Admin.models import *
from User.models import *
from django.db.models import Sum
from django.contrib import messages
# Create your views here.
# District
def District(request):
    if "aid" in request.session:
        dis=tb1_district.objects.all()
        if request.method=="POST":
            tb1_district.objects.create(district_name=request.POST.get("District"))
            return redirect("Admin:District")
        else:
            return render(request,'Admin\District.html',{'District':dis})
    else:
        return redirect("Guest:Login")
    
def deletedistrict(request,did):
    tb1_district.objects.get(id=did).delete()
    return redirect('Admin:District')
    
def editdistrict(request,eid):
    editdata=tb1_district.objects.get(id=eid)
    if request.method=="POST":
       editdata.district_name=request.POST.get("District") 
       editdata.save()
       return redirect('Admin:District')
    else:
        return render(request,'Admin/District.html',{'edit':editdata})
    
    # Category
def Category(request):
    cat=tb1_category.objects.all()
    if request.method=="POST":
        tb1_category.objects.create(category_name=request.POST.get("Category"))
        return redirect("Admin:Category")
    else:
        return render(request,'Admin\Category.html',{'Category':cat})
    
def deletedcategory(request,did):
    tb1_category.objects.get(id=did).delete()
    return redirect('Admin:Category')

def editcategory(request,eid):
    editdataa=tb1_category.objects.get(id=eid)
    if request.method=="POST":
       editdataa.category_name=request.POST.get("Category") 
       editdataa.save()
       return redirect('Admin:Category')
    else:
        return render(request,'Admin/Category.html',{'edit':editdataa})
    
    # Admin Registeration
def Adminregisteration(request):
    if "aid" in request.session:
        admin=tb1_adminreg.objects.all()
        if request.method=="POST":
            tb1_adminreg.objects.create(pharmacist_name=request.POST.get("name"),pharmacist_email=request.POST.get("email"),pharmacist_contact=request.POST.get("contact"),pharmacist_password=request.POST.get("password"),pharmacist_qualification=request.POST.get("qualification"),pharmacist_licence=request.POST.get("licence"))
            return redirect("Admin:Adminregisteration")
        else:
            return render(request,'Admin/Adminregisteration.html',{'Adminregisteration':admin})
    else:
        return redirect("Guest:Login")

def deletedadmin(request,did):
    tb1_adminreg.objects.get(id=did).delete()
    return redirect('Admin:Adminregisteration')

def editadmin(request,eid):
    editdata=tb1_adminreg.objects.get(id=eid)
    if request.method=="POST":
       editdata.pharmacist_name=request.POST.get("name") 
       editdata.pharmacist_email=request.POST.get("email") 
       editdata.pharmacist_contact=request.POST.get("contact") 
       editdata.pharmacist_password=request.POST.get("password") 
       editdata.pharmacist_qualification=request.POST.get("qualification")
       editdata.pharmacist_licence=request.POST.get("licence")  
       editdata.save()
       return redirect('Admin:Adminregisteration')
    else:
        return render(request,'Admin/Adminregisteration.html',{'edit':editdata})
    
    #place with foreignkey district
def PlaceInsertSelect(request):
    if "aid" in request.session:
        district=tb1_district.objects.all()
        place=tb1_place.objects.all()
        if request.method=="POST":
            placename=request.POST.get("txt_place") 
            pincode=request.POST.get("txt_pincode") 
            DistrictID=tb1_district.objects.get(id=request.POST.get("sel_district"))
            tb1_place.objects.create(place_name=placename,place_pincode=pincode,district=DistrictID)
            return redirect("Admin:PlaceInsertSelect")
        else:
            return render(request,'Admin/Place.html',{'District':district,'Place':place})
    else:
        return redirect("Guest:Login")
    
def deleteplace(request,did):
    tb1_place.objects.get(id=did).delete()
    return redirect('Admin:PlaceInsertSelect')

def editplace(request,eid):
    district=tb1_district.objects.all()
    editdata1=tb1_place.objects.get(id=eid)
    if request.method=="POST":
       editdata1.place_name=request.POST.get("txt_place")
       editdata1.place_pincode=request.POST.get("txt_pincode")
       editdata1.district=tb1_district.objects.get(id=request.POST.get("sel_district"))
       editdata1.save()
       return redirect('Admin:PlaceInsertSelect')
    else:
        return render(request,'Admin/Place.html',{'edit':editdata1,'District':district})

    #subcategory with foriegnkey category
def SubcategoryInsertSelect(request):
    category=tb1_category.objects.all()
    subcategory=tb1_subcat.objects.all()
    if request.method=="POST":
        subcatname=request.POST.get("txt_subcat") 
        CategoryID=tb1_category.objects.get(id=request.POST.get("sel_category"))
        tb1_subcat.objects.create(subcat_name=subcatname,category=CategoryID)
        return redirect("Admin:SubcategoryInsertSelect")
    else:
        return render(request,'Admin/Subcategory.html',{'Category':category,'Subcategory':subcategory})
    
def deletesubcat(request,did):
    tb1_subcat.objects.get(id=did).delete()
    return redirect('Admin:SubcategoryInsertSelect')

def editsubcat(request,eid):
    category=tb1_category.objects.all()
    editdata1=tb1_subcat.objects.get(id=eid)
    if request.method=="POST":
       editdata1.subcat_name=request.POST.get("txt_subcat") 
       editdata1.category=tb1_category.objects.get(id=request.POST.get("sel_category"))
       editdata1.save()
       return redirect('Admin:SubcategoryInsertSelect')
    else:
        return render(request,'Admin/Subcategory.html',{'edit':editdata1,'Category':category})
    
    #department
def Department(request):
    dept=tb1_department.objects.all()
    if request.method=="POST":
        tb1_department.objects.create(department_name=request.POST.get("txt_deptname"))
        return redirect("Admin:Department")
    else:
        return render(request,'Admin\Department.html',{'Department':dept})
    
def deletedepartment(request,did):
    tb1_department.objects.get(id=did).delete()
    return redirect('Admin:Department')
    
def editdepartment(request,eid):
    editdataaa=tb1_department.objects.get(id=eid)
    if request.method=="POST":
       editdataaa.department_name=request.POST.get("txt_deptname") 
       editdataaa.save()
       return redirect('Admin:Department')
    else:
        return render(request,'Admin/Department.html',{'edit':editdataaa})

    
    #designation
def Designation(request):
    desg=tb1_designation.objects.all()
    if request.method=="POST":
        tb1_designation.objects.create(designation_name=request.POST.get("txt_desgname"))
        return redirect("Admin:Designation")
    else:
        return render(request,'Admin\Designation.html',{'Designation':desg})
    
def deletedesignation(request,did):
    tb1_designation.objects.get(id=did).delete()
    return redirect('Admin:Designation')

def editdesignation(request,eid):
    editdataaa=tb1_designation.objects.get(id=eid)
    if request.method=="POST":
       editdataaa.designation_name=request.POST.get("txt_desgname") 
       editdataaa.save()
       return redirect('Admin:Designation')
    else:
        return render(request,'Admin/Designation.html',{'edit':editdataaa})


    #employee with foreignkey department and designation
def EmployeeInsertSelect(request):
    department=tb1_department.objects.all()
    designation=tb1_designation.objects.all()
    emp=tb1_employee.objects.all()
    if request.method=="POST":
        empname=request.POST.get("txt_name") 
        contact=request.POST.get("txt_contact")
        basicpay=request.POST.get("txt_basicpay") 
        DepartmentID=tb1_department.objects.get(id=request.POST.get("sel_department"))
        DesignationID=tb1_designation.objects.get(id=request.POST.get("sel_designation"))
        tb1_employee.objects.create(emp_name=empname,emp_contact=contact,emp_basicpay=basicpay,department=DepartmentID,designation=DesignationID)
        return redirect("Admin:EmployeeInsertSelect")
    else:
        return render(request,'Admin/Employee.html',{'Department':department,'Designation':designation,'Employee':emp})
    

def deleteemp(request,did):
    tb1_employee.objects.get(id=did).delete()
    return redirect('Admin:EmployeeInsertSelect')

def editemp(request,eid):
    department=tb1_department.objects.all()
    designation=tb1_designation.objects.all()
    editdata1=tb1_employee.objects.get(id=eid)
    if request.method=="POST":
       editdata1.emp_name=request.POST.get("txt_name")
       editdata1.emp_contact=request.POST.get("txt_contact")
       editdata1.emp_basicpay=request.POST.get("txt_basicpay")
       editdata1.department=tb1_department.objects.get(id=request.POST.get("sel_department"))
       editdata1.designation=tb1_designation.objects.get(id=request.POST.get("sel_designation"))
       editdata1.save()
       return redirect("Admin:EmployeeInsertSelect")
    else:
        return render(request,'Admin/Employee.html',{'edit':editdata1,'Department':department,'Designation':designation})

#Brand(project start)
def BrandInsertSelect(request):
    if "aid" in request.session:
        brand=tbl_brand.objects.all()
        if request.method=="POST":
            tbl_brand.objects.create(brand_name=request.POST.get("txt_brand"))
            return redirect("Admin:BrandInsertSelect")
        else:
            return render(request,'Admin/Brand.html',{'Brand':brand})
    else:
        return redirect("Guest:Login")
    
def deletebrand(request,did):
    tbl_brand.objects.get(id=did).delete()
    return redirect('Admin:BrandInsertSelect')

def editbrand(request,eid):
    editdata=tbl_brand.objects.get(id=eid)
    if request.method=="POST":
       editdata.brand_name=request.POST.get("txt_brand") 
       editdata.save()
       return redirect('Admin:BrandInsertSelect')
    else:
       return render(request,'Admin/Brand.html',{'edit':editdata})
    
    #Quantitytype
def QtypeInsertSelect(request):
    if "aid" in request.session:
        qtype=tbl_qtype.objects.all()
        if request.method=="POST":
            tbl_qtype.objects.create(q_type=request.POST.get("txt_qtype"))
            return redirect("Admin:QtypeInsertSelect")
        else:
            return render(request,'Admin/Quantitytype.html',{'Quantitytype':qtype})
    else:
        return redirect("Guest:Login")
    
def deleteqtype(request,did):
    tbl_qtype.objects.get(id=did).delete()
    return redirect('Admin:QtypeInsertSelect')

def editqtype(request,eid):
    editdata=tbl_qtype.objects.get(id=eid)
    if request.method=="POST":
       editdata.q_type=request.POST.get("txt_qtype") 
       editdata.save()
       return redirect('Admin:QtypeInsertSelect')
    else:
       return render(request,'Admin/Quantitytype.html',{'edit':editdata})
    

    
    #Medicine
def MedicineInsertSelect(request):
    if "aid" in request.session:
        medicine=tbl_medicine.objects.all()
        qtype=tbl_qtype.objects.all()
        if request.method=="POST":
            medicinename=request.POST.get("txt_medname") 
            medicineprice=request.POST.get("txt_price")
            qtype=tbl_qtype.objects.get(id=request.POST.get("sel_qtype"))
            tbl_medicine.objects.create(medicine_name=medicinename,q_type=qtype,medicine_price=medicineprice)
            return redirect("Admin:MedicineInsertSelect")
        else:
            return render(request,'Admin/Medicine.html',{'Medicine':medicine,'Quantitytype':qtype})
    else:
        return redirect("Guest:Login")
    
def deletemedicine(request,did):
    tbl_medicine.objects.get(id=did).delete()
    return redirect('Admin:MedicineInsertSelect')

def editmedicine(request,eid):
    editdata=tbl_medicine.objects.get(id=eid)
    qtype=tbl_qtype.objects.all()
    if request.method=="POST":
       editdata.medicine_name=request.POST.get("txt_medname") 
       editdata.q_type=tbl_qtype.objects.get(id=request.POST.get("sel_qtype"))
       editdata.medicine_price=request.POST.get("txt_price")
       editdata.save()
       return redirect('Admin:MedicineInsertSelect')
    else:
       return render(request,'Admin/Medicine.html',{'edit':editdata,'Quantitytype':qtype})
  

    #Filephoto browser
def medphoto(request,id):
    gall=tbl_gallery.objects.filter(medicine=id)
    photo=tbl_gallery.objects.all()
    if request.method=="POST":
        photo=request.FILES.get('txt_file')
        medid=tbl_medicine.objects.get(id=id)
        tbl_gallery.objects.create(gallery_file=photo,medicine=medid)
        return redirect("Admin:medphoto",id)
    else:
        return render(request,'Admin\Gallery.html',{'photo':gall,'photo1':photo})
    
def deletemedphoto(request,id):
    tbl_gallery.objects.get(id=id).delete()
    return redirect('Admin:MedicineInsertSelect') 
    
    #stock
def stock(request,id):
    stock=tbl_stock.objects.filter(medicine=id)
    if request.method=="POST":
        stock_qty=request.POST.get("txt_stock")
        medid=tbl_medicine.objects.get(id=id)
        tbl_stock.objects.create(stock_qty=stock_qty,medicine=medid)
        return redirect("Admin:stock",id)
    else:
        return render(request,'Admin\stock.html',{'stock':stock})
    
def deletestock(request,id):
    tbl_stock.objects.get(id=id).delete()
    return redirect('Admin:MedicineInsertSelect') 
    
    #deliverboy
def Deliveryboy(request):
    if "aid" in request.session:
        deliveryboy=tbl_deliveryboy.objects.all()
        if request.method=="POST":
            name=request.POST.get("txt_name")
            email=request.POST.get("txt_email")
            address=request.POST.get("txt_address")
            contact=request.POST.get("txt_contact")
            password=request.POST.get("txt_password")
            filephoto=request.FILES.get("file_photo")
            fileproof=request.FILES.get("file_proof")
            tbl_deliveryboy.objects.create(db_name=name,db_email=email,db_address=address,db_contact=contact,db_password=password,db_photo=filephoto,db_proof=fileproof)
            return render(request,"Admin\Deliveryboy.html")
        else:
            return render(request,'Admin\Deliveryboy.html',{'Deliveryboy':deliveryboy})
    else:
        return redirect("Guest:Login")
        
def deletedeliveryboy(request,did):
    tbl_deliveryboy.objects.get(id=did).delete()
    return redirect('Admin:Deliveryboy')

def editdeliveryboy(request,eid):
    editdata=tbl_deliveryboy.objects.get(id=eid)
    if request.method=="POST":
       editdata.db_name=request.POST.get("txt_name") 
       editdata.db_email=request.POST.get("txt_email") 
       editdata.db_address=request.POST.get("txt_address") 
       editdata.db_contact=request.POST.get("txt_contact") 
       editdata.save()
       return redirect('Admin:Deliveryboy')
    else:
        return render(request,'Admin/Deliveryboy.html',{'data':editdata})
       
     
def Homepage(request):
    if "aid" in request.session:
        return render(request,'Admin/Homepage.html')
    else:
        return redirect("Guest:Login")

def Userverification(request):
    if "aid" in request.session:
        userverification=tbl_user.objects.filter(user_status=0)
        useraccepted=tbl_user.objects.filter(user_status=1)
        userrejected=tbl_user.objects.filter(user_status=2)
        return render(request,'Admin/Userverification.html',{'userverification':userverification,'useraccepted':useraccepted,'userrejected':userrejected})
    else:
        return redirect("Guest:Login")
                                    
def userverify(request,id):
    Admin=tbl_user.objects.get(id=id)
    Admin.user_status=1
    Admin.save()
    return redirect("Admin:Userverification")

def userreject(request,id):
    Admin=tbl_user.objects.get(id=id)
    Admin.user_status=2
    Admin.save()
    return redirect("Admin:Userverification")

def usercomplaint(request):
    if "aid" in request.session:
        newcomplaint=tbl_complaint.objects.filter(comp_status=0)
        solvedcomplaint=tbl_complaint.objects.filter(comp_status=1)
        return render(request,'Admin/Viewusercomplaint.html',{'data':newcomplaint,'data2':solvedcomplaint})
    else:
        return redirect("Guest:Login")

def complaintreply(request,id):
    comp=tbl_complaint.objects.get(id=id)
    if request.method=="POST":
        comp.comp_reply=request.POST.get("txt_reply")
        comp.comp_replydate=datetime.now()
        comp.comp_status=1
        comp.save()
        return redirect("Admin:usercomplaint")
    else:        
        return render(request,'Admin/Complaintreply.html')

def Viewfeedback(request):
    if "aid" in request.session:
        feedback=tbl_feedback.objects.all()
        return render(request,'Admin/Viewfeedback.html',{'Feedback':feedback})
    else:
        return redirect("Guest:Login")

def Searchmedicine(request,prid):
    viewmed=tbl_medicine.objects.all()
    medicine=tbl_gallery.objects.filter(medicine__in=viewmed)
    for i in medicine:
        total_stock = tbl_stock.objects.filter(medicine=i.medicine.id).aggregate(total=Sum('stock_qty'))['total']
        total_cart = tbl_cart.objects.filter(medicine=i.medicine.id).aggregate(total=Sum('cart_qty'))['total']
        # print(total_stock)
        # print(total_cart)
        if total_stock is None:
            total_stock = 0
        if total_cart is None:
            total_cart = 0
        total =  total_stock - total_cart
        i.total_stock = total
    return render(request,'Admin/Searchmedicine.html',{'Viewmedicine':medicine,'prid':prid})

def ajaxsearch(request):
    medicines=tbl_medicine.objects.filter(medicine_name__istartswith =request.GET.get("name"))
    medicine=tbl_gallery.objects.filter(medicine__in=medicines)
    return render(request,'Admin/AjaxSearch.html',{'medicine':medicine})

def Addcart(request,pid,prid):
    medicinedata=tbl_medicine.objects.get(id=pid)
    pdata=tbl_prescription.objects.get(id=prid)
    bookingcount=tbl_booking.objects.filter(prescription=pdata,booking_status=0).count()
    if bookingcount>0:
        bookingdata=tbl_booking.objects.get(prescription=pdata,booking_status=0)
        cartcount=tbl_cart.objects.filter(booking=bookingdata,medicine=medicinedata).count()
        if cartcount>0:
            return render(request,"Admin/Searchmedicine.html",{'msg':"Already added",'prid':prid})
        else:
            
            tbl_cart.objects.create(booking=bookingdata,medicine=medicinedata)
            return render(request,"Admin/Searchmedicine.html",{'msg':"Added To cart",'prid':prid})
    else:
        
        bookingdata = tbl_booking.objects.create(prescription=pdata)
        tbl_cart.objects.create(booking=tbl_booking.objects.get(id=bookingdata.id),medicine=medicinedata)
        return render(request,"Admin/Searchmedicine.html",{'msg':"Added To cart",'prid':prid})

def Viewprescription(request):
    if "aid" in request.session:
        prescription=tbl_prescription.objects.filter(prescription_status=1)
        return render(request,'Admin\Viewprescription.html',{'Viewprescription':prescription})
    else:
        return redirect("Guest:Login")

def Viewmedicine(request):
    if "aid" in request.session:
        medicine=tbl_medicine.objects.all()
        return render(request,'Admin\Viewmedicine.html',{'Viewmedicine':medicine})
    else:
        return redirect("Guest:Login")

def Mycart(request,id):
    pdata=tbl_prescription.objects.get(id=id)
    if request.method=="POST":
        bookingdata=tbl_booking.objects.get(id=request.session["bookingid"])
        cart = tbl_cart.objects.filter(booking=bookingdata)
        for i in cart:
            i.cart_status = 1
            i.save()
        bookingdata.booking_totalamount=request.POST.get("carttotalamt")
        bookingdata.booking_status=1
        bookingdata.save()
        pdata.prescription_status=3
        pdata.save()
        return redirect("Admin:Homepage")
    else:
        bookcount = tbl_booking.objects.filter(prescription=pdata,booking_status=0).count()
        
        if bookcount > 0:
            book = tbl_booking.objects.get(prescription=pdata,booking_status=0)
            request.session["bookingid"] = book.id
            cart = tbl_cart.objects.filter(booking=book)
            for i in cart:
                    med=tbl_gallery.objects.filter(medicine=i.medicine.id).last()
                    i.photo=med.gallery_file
                    #print(med.gallery_file)
                    total_stock = tbl_stock.objects.filter(medicine=i.medicine.id).aggregate(total=Sum('stock_qty'))['total']
                    total_cart = tbl_cart.objects.filter(medicine=i.medicine.id, cart_status=1).aggregate(total=Sum('cart_qty'))['total']
                    # print(total_stock)
                    # print(total_cart)
                    if total_stock is None:
                        total_stock = 0
                    if total_cart is None:
                        total_cart = 0
                    total =  total_stock - total_cart
                    i.total_stock = total
            return render(request,"Admin/MyCart.html",{'cartdata':cart,'id':id})
        else:
            return render(request,"Admin/MyCart.html",{'id':id})

def DelCart(request,did,id):
   tbl_cart.objects.get(id=did).delete()
   return redirect("Admin:Mycart",id)

def CartQty(request):
   qty=request.GET.get('QTY')
   cartid=request.GET.get('ALT')
   cartdata=tbl_cart.objects.get(id=cartid)
   cartdata.cart_qty=qty
   cartdata.save()
   return redirect("Admin:Mycart") 

def Viewbooking(request):
    if "aid" in request.session: 
        booking=tbl_booking.objects.all()
        return render(request,'Admin\Viewbooking.html',{'Viewbooking':booking})
    else:
        return redirect("Guest:Login")

    
def ViewBookedmedicine(request,id):
    viewmed=tbl_cart.objects.filter(booking=id)
    return render(request,'Admin/ViewBookedmedicine.html',{'ViewBookedmedicine':viewmed})

def Prescriptionverification(request):
    if "aid" in request.session: 
        prescriptionverification=tbl_prescription.objects.filter(prescription_status=0)
        prescriptionaccepted=tbl_prescription.objects.filter(prescription_status=1)
        prescriptionrejected=tbl_prescription.objects.filter(prescription_status=2)
        return render(request,'Admin/Prescriptionverification.html',{'prescriptionverification':prescriptionverification,'prescriptionaccepted':prescriptionaccepted,'prescriptionrejected':prescriptionrejected})
    else:
        return redirect("Guest:Login") 
                              
def prescriptionverify(request,id):
    Admin=tbl_prescription.objects.get(id=id)
    Admin.prescription_status=1
    Admin.save()
    return redirect("Admin:Prescriptionverification")

def prescriptionreject(request, id):
    if request.method == "POST":
        prescription = tbl_prescription.objects.get(id=id)
        reason = request.POST.get("reason", "").strip()
        
        if reason:
            prescription.prescription_status = 2  # Mark as Rejected
            prescription.reject_reason = reason
            prescription.save()
            messages.success(request, "Prescription rejected successfully.")
        else:
            messages.error(request, "Rejection reason is required.")
        
    return redirect("Admin:Prescriptionverification")
           
def Adddescription(request,id,bid): 
    cart=tbl_cart.objects.get(id=id) 
    if request.method == "POST": 
        cart.medicine_discription=request.POST.get("txt_description") 
        cart.save()
        return redirect('Admin:ViewBookedmedicine',bid) 
    else: 
        return render(request,'Admin/Addmeddescription.html')

def Viewdeliveryboy(request,id):
    viewdb=tbl_deliveryboy.objects.all()
    return render(request,'Admin/Viewdeliveryboy.html',{'Viewdeliveryboy':viewdb,'bid':id})

def assign(request,did,bid):
    bk=tbl_booking.objects.get(id=bid)
    bk.deliveryboy=tbl_deliveryboy.objects.get(id=did)
    bk.save()
    return redirect('Admin:Viewbooking')


def OrderPacked(request,id):
    bk=tbl_booking.objects.get(id=id)
    bk.booking_status=3
    bk.save()
    return redirect("Admin:Viewbooking")


def logout(request):
    del request.session["aid"]
    return redirect("Guest:Login")