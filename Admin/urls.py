from django.urls import path
from Admin import views
app_name="Admin"
urlpatterns = [
    path('District/',views.District,name="District"),
    path('logout/',views.logout,name="logout"),
    path('deletedistrict/<int:did>',views.deletedistrict,name="deletedistrict"),
    path('editdistrict/<int:eid>',views.editdistrict,name="editdistrict"),

    path('Category/',views.Category,name="Category"),
    path('deletedcategory/<int:did>',views.deletedcategory,name="deletedcategory"),
    path('editcategory/<int:eid>',views.editcategory,name="editcategory"),

    path('Adminregisteration/',views.Adminregisteration,name="Adminregisteration"),
    path('deletedadmin/<int:did>',views.deletedadmin,name="deletedadmin"),
    path('editadmin/<int:eid>',views.editadmin,name="editadmin"),

    path('Place/',views.PlaceInsertSelect,name="PlaceInsertSelect"),
    path('deleteplace/<int:did>',views.deleteplace,name="deleteplace"),
    path('editplace/<int:eid>',views.editplace,name="editplace"),


    path('Subcategory/',views.SubcategoryInsertSelect,name="SubcategoryInsertSelect"),
    path('deletesubcat/<int:did>',views.deletesubcat,name="deletesubcat"),
    path('editsubcat/<int:eid>',views.editsubcat,name="editsubcat"),

    path('Department/',views.Department,name="Department"),
    path('deletedepartment/<int:did>',views.deletedepartment,name="deletedepartment"),
    path('editdepartment/<int:eid>',views.editdepartment,name="editdepartment"),

    path('Designation/',views.Designation,name="Designation"),
    path('deletedesignation/<int:did>',views.deletedesignation,name="deletedesignation"),
    path('editdesignation/<int:eid>',views.editdesignation,name="editdesignation"),

    path('Employee/',views.EmployeeInsertSelect,name="EmployeeInsertSelect"),
    path('deleteemp/<int:did>',views.deleteemp,name="deleteemp"),
    path('editemp/<int:eid>',views.editemp,name="editemp"),

    path('Brand/',views.BrandInsertSelect,name="BrandInsertSelect"),
    path('deletebrand/<int:did>',views.deletebrand,name="deletebrand"),
    path('editbrand/<int:eid>',views.editbrand,name="editbrand"),

    path('Quantitytype/',views.QtypeInsertSelect,name="QtypeInsertSelect"),
    path('deleteqtype/<int:did>',views.deleteqtype,name="deleteqtype"),
    path('editqtype/<int:eid>',views.editqtype,name="editqtype"),


    path('Medicine/',views.MedicineInsertSelect,name="MedicineInsertSelect"),
    path('deletemedicine/<int:did>',views.deletemedicine,name="deletemedicine"),
    path('editmedicine/<int:eid>',views.editmedicine,name="editmedicine"),

    path('medphoto/<int:id>',views.medphoto,name="medphoto"),
    path('deletemedphoto/<int:id>',views.deletemedphoto,name="deletemedphoto"),

    path('stock/<int:id>',views.stock,name="stock"),
    path('deletestock/<int:id>',views.deletestock,name="deletestock"),

    path('Deliveryboy/',views.Deliveryboy,name="Deliveryboy"),
    path('deletedeliveryboy/<int:did>',views.deletedeliveryboy,name="deletedeliveryboy"),
    path('editdeliveryboy/<int:eid>',views.editdeliveryboy,name="editdeliveryboy"),

    path('Viewusercomplaint/',views.usercomplaint,name="usercomplaint"),

    path('Homepage/',views.Homepage,name="Homepage"),

    path('Userverification/',views.Userverification,name="Userverification"),
    path('userverify/<int:id>',views.userverify,name="userverify"),
    path('userreject/<int:id>',views.userreject,name="userreject"),

    path('Complaintreply/<int:id>',views.complaintreply,name="complaintreply"),

    path('Viewfeedback/',views.Viewfeedback,name="Viewfeedback"),

    path('Searchmedicine/<int:prid>',views.Searchmedicine,name="Searchmedicine"),
    path('ajaxsearch/',views.ajaxsearch,name="ajaxsearch"),
    path('Addcart/<int:pid>/<int:prid>',views.Addcart,name="Addcart"),

    path('Viewprescription/',views.Viewprescription,name="Viewprescription"),

    path('Viewmedicine/',views.Viewmedicine,name="Viewmedicine"),
    path('Mycart/<int:id>',views.Mycart, name='Mycart'),
    path("DelCart/<int:did>/<int:id>", views.DelCart,name="delcart"),
    path("CartQty/", views.CartQty,name="cartqty"),

    path('Viewbooking/',views.Viewbooking,name="Viewbooking"),
    path('ViewBookedmedicine/<int:id>',views.ViewBookedmedicine,name="ViewBookedmedicine"),

    path('Prescriptionverification/',views.Prescriptionverification,name="Prescriptionverification"),
    path('prescriptionverify/<int:id>',views.prescriptionverify,name="prescriptionverify"),
    path('prescriptionreject/<int:id>',views.prescriptionreject,name="prescriptionreject"),


    path('OrderPacked/<int:id>',views.OrderPacked,name="OrderPacked"),

    path('Adddescription/<int:id>/<int:bid>',views.Adddescription,name="Adddescription"),

    path('Viewdeliveryboy/<int:id>',views.Viewdeliveryboy,name="Viewdeliveryboy"),
    path('assign/<int:did>/<int:bid>',views.assign,name="assign"),
]