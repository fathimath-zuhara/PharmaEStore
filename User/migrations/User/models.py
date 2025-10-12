from django.db import models
from Guest.models import *

# Create your models here.
class tbl_prescription(models.Model):
    prescription_file=models.FileField(upload_to="Assets/Prescription")
    prescription_date=models.DateField(auto_now_add=True)
    prescription_status=models.IntegerField(default=0)
    user=models.ForeignKey(tbl_user,on_delete=models.CASCADE)
    reject_reason=models.CharField(max_length=100,null=True)

    
class tbl_complaint(models.Model):
    comp_title=models.CharField(max_length=20)
    comp_content=models.CharField(max_length=60)
    comp_date=models.DateField(auto_now_add=True)
    comp_reply=models.CharField(max_length=10)
    comp_replydate=models.DateField(null=True)
    comp_status=models.IntegerField(default=0)
    user_id=models.ForeignKey(tbl_user,on_delete=models.CASCADE,null=True)



class tbl_feedback(models.Model):
    fb_content=models.CharField(max_length=50)
    user=models.ForeignKey(tbl_user,on_delete=models.CASCADE)
    date=models.DateField(auto_now_add=True)


class tbl_booking(models.Model):
    booking_date=models.DateField(auto_now_add=True)
    booking_status=models.IntegerField(default=0)
    deliveryboy=models.ForeignKey(tbl_deliveryboy,on_delete=models.CASCADE,null=True)
    prescription=models.ForeignKey(tbl_prescription,on_delete=models.CASCADE)
    booking_totalamount=models.CharField(max_length=50)

class tbl_cart(models.Model):
    medicine=models.ForeignKey(tbl_medicine,on_delete=models.CASCADE)
    cart_qty=models.IntegerField(default=1)
    booking=models.ForeignKey(tbl_booking,on_delete=models.CASCADE)
    cart_status=models.IntegerField(default=0)
    medicine_discription=models.CharField(max_length=200)

class tbl_rating(models.Model):
    rating_data=models.IntegerField()
    rating_review=models.CharField(max_length=500)
    datetime=models.DateTimeField(auto_now_add=True)
    user_id=models.ForeignKey(tbl_user,on_delete=models.CASCADE,null=True)
