# Pharma E-Store (Django & MySQL)

**Pharma E-Store** is a web-based medicine ordering system developed using **Python (Django Framework)** and **MySQL**.  
This platform allows users to upload prescriptions online, which are then verified by an **admin pharmacist**.  
Only after verification, the pharmacist provides the required medicines for purchase and delivery.

## Key Features

### User Module
- Secure registration and login  
- Upload medical prescriptions (image or PDF)  
- View medicines approved by the pharmacist  
- Place orders only after prescription verification  
- Choose **COD or UPI payment**  
- Track delivery status  
- Give feedback or raise complaints  

### Pharmacist / Admin Module
- Verify uploaded prescriptions  
- Add or approve medicines based on prescriptions  
- Manage medicine stock and pricing  
- Handle orders and payments  
- Assign deliveries to delivery personnel  
- Manage users, feedback, and reports  

### Delivery Module
- Access assigned deliveries  
- Update delivery status after dispatch and delivery  

---

## Workflow Summary

1. **User** uploads a valid medical prescription  
2. **Pharmacist (Admin)** verifies the prescription and lists the corresponding medicines  
3. **User** places an order from approved medicines  
4. **Payment** is done via **Cash on Delivery (COD)** or **UPI**  
5. **Pharmacist/Admin** confirms the order and assigns a **delivery person**  
6. **Delivery person** delivers medicines and updates the delivery status  
7. **User** receives the medicines and can provide feedback  

---

## Project Structure
