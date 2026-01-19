# Sofia Health Engineer Project

## 📌 Project Overview
This project was built as part of the **Hatchways Django + Stripe Skills Assessment**.  
It demonstrates the ability to create a Django REST API that supports **appointment scheduling** and integrates a **mock Stripe payment flow** using test keys.  

The application is intentionally kept simple but covers all the required functionality:
- A Django model for appointments with relevant fields.
- A REST API to create and list appointments.
- Integration with Stripe test keys to create a mock payment intent.
- A short README with setup and explanation.

---

## 🏗️ Features Implemented
1. **Appointment Model**
   - Fields:
     - `provider_name` → Name of the doctor or provider.
     - `appointment_time` → Date and time of the appointment.
     - `client_email` → Email address of the client.
   - Example:
     ```json
     {
       "provider_name": "Dr. Smith",
       "appointment_time": "2025-10-01T10:00:00Z",
       "client_email": "patient@example.com"
     }
     ```

2. **Appointment API**
   - Endpoint: `/api/appointments/`
   - Methods:
     - `GET` → List all appointments.
     - `POST` → Create a new appointment.
   - Implemented using Django REST Framework (`generics.ListCreateAPIView`).

3. **Stripe Mock Payment**
   - Endpoint: `/api/pay/`
   - Uses **Stripe test keys** (`sk_test_...`) to create a **PaymentIntent**.
   - Returns a `client_secret` that represents a mock payment.
   - No real money is charged.
   - Example response:
     ```json
     {
       "client_secret": "pi_3M...secret_123"
     }
     ```

4. **Django Admin**
   - Appointments are also registered in Django Admin (`/admin/`) for easy inspection.

---

## ⚙️ Project Structure
