from django.db import models


# Create your models here.

class tb1_district(models.Model):
    district_name=models.CharField(max_length=20)

class tb1_category(models.Model):
    category_name=models.CharField(max_length=20)

class tb1_adminreg(models.Model):
    pharmacist_name=models.CharField(max_length=20)
    pharmacist_email=models.CharField(max_length=50)
    pharmacist_contact=models.CharField(max_length=10)
    pharmacist_password=models.CharField(max_length=50)
    pharmacist_qualification=models.CharField(max_length=50)
    pharmacist_licence=models.CharField(max_length=50)
    

class tb1_place(models.Model):
    district=models.ForeignKey(tb1_district,on_delete=models.CASCADE)
    place_name=models.CharField(max_length=30)
    place_pincode=models.CharField(max_length=30)

class tb1_subcat(models.Model):
    category=models.ForeignKey(tb1_category,on_delete=models.CASCADE)
    subcat_name=models.CharField(max_length=30)

class tb1_department(models.Model):
    department_name=models.CharField(max_length=50)

class tb1_designation(models.Model):
    designation_name=models.CharField(max_length=50)


class tb1_employee(models.Model):
    emp_name=models.CharField(max_length=20)
    department=models.ForeignKey(tb1_department,on_delete=models.CASCADE)
    designation=models.ForeignKey(tb1_designation,on_delete=models.CASCADE)
    emp_contact=models.CharField(max_length=30)
    emp_basicpay=models.CharField(max_length=30)

class tbl_brand(models.Model):
    brand_name=models.CharField(max_length=30)

class tbl_qtype(models.Model):
    q_type=models.CharField(max_length=30)

class tbl_medicine(models.Model):
    medicine_name=models.CharField(max_length=20)
    q_type=models.ForeignKey(tbl_qtype,on_delete=models.CASCADE)
    medicine_price=models.CharField(max_length=30)
    

class tbl_deliveryboy(models.Model):
    db_name=models.CharField(max_length=20)
    db_email=models.CharField(max_length=30)
    db_address=models.CharField(max_length=30)
    db_contact=models.CharField(max_length=10)
    db_password=models.CharField(max_length=30)
    db_photo=models.FileField(upload_to="Asset/Deliveyboy")
    db_proof=models.FileField(upload_to="Asset/Deliveyboy")

class tbl_gallery(models.Model):
    gallery_file=models.FileField(upload_to="Asset/Medicine")
    medicine=models.ForeignKey(tbl_medicine,on_delete=models.CASCADE)

class tbl_stock(models.Model):
    stock_qty=models.CharField(max_length=50)
    stock_date=models.DateField(auto_now_add=True)
    medicine=models.ForeignKey(tbl_medicine,on_delete=models.CASCADE)










