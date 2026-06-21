# MediVault API Documentation

## Table of Contents

- [Getting Started](#getting-started)
- [Frontend Routes](#frontend-routes)
- [Authentication Module](#authentication-module)
- [Patients Module](#patients-module)
- [Doctors Module](#doctors-module)
- [Access Requests Module](#access-requests-module)
- [Emergency Contacts Module](#emergency-contacts-module)
- [Prescriptions Module](#prescriptions-module)
- [Reports Module](#reports-module)

---

## Frontend Routes

### Patient Dashboard Routes

```
/login                          - Login Page
/register                       - Registration Page
/patient/dashboard              - Patient Dashboard
/patient/profile                - Patient Profile Management
/patient/doctors                - Search & Browse Doctors
/patient/access-requests        - Manage Doctor Access Requests
/patient/emergency-contacts     - Manage Emergency Contacts
/patient/reports                - View & Upload Reports
/patient/prescriptions          - View Prescriptions
```

### Doctor Dashboard Routes

```
/login                          - Login Page
/register                       - Registration Page
/doctor/dashboard               - Doctor Dashboard
/doctor/profile                 - Doctor Profile Management
/doctor/patients                - Search Patients
/doctor/access-history          - View Access Request History
/doctor/reports                 - Upload Reports for Patients
/doctor/prescriptions           - Create Prescriptions for Patients
```

---

## Getting Started

### Base URL

```
http://localhost:8000/api/
```

All endpoints in this documentation are relative to the base URL above.

### Authentication

All protected endpoints require JWT authentication. Add the following header to your requests:

```
Authorization: Bearer <access_token>
```

**Example:**
```
Authorization: Bearer eyJhbGciOiJIUzI1NiIs...
```

---

## User Roles & Permissions

### PATIENT

**Allowed Features:**
- Create Patient Profile
- View Own Profile
- Search Doctors
- Send Emergency Contact Requests
- Manage Emergency Contacts
- View Reports
- View Prescriptions
- Manage Doctor Access Requests

### DOCTOR

**Allowed Features:**
- Create Doctor Profile
- View Own Profile
- Search Patients
- Send Access Requests
- View Approved Patient Profiles
- Upload Reports
- Upload Prescriptions
- View Access History

---

## Allowed Field Values

### Patient Profile - Gender Values

```
MALE
FEMALE
OTHER
```

### Patient Profile - Blood Group Values

```
A+    A-    B+    B-    AB+    AB-    O+    O-
```

### Doctor Profile - Specialization Values

```
GENERAL
CARDIOLOGY
DERMATOLOGY
NEUROLOGY
ORTHOPEDICS
PEDIATRICS
```

---

## Search Endpoints Reference

### Doctor Search (`GET /api/doctors/search/`)

**Query Parameters:**
- `name` (optional) - Filter by doctor name
- `specialization` (optional) - Filter by specialization

**Behavior:**
- If no filters provided, returns all doctors
- Filters can be used together

**Examples:**
```
GET /api/doctors/search/
→ Returns all doctors

GET /api/doctors/search/?name=amit
→ Returns doctors whose names contain "amit"

GET /api/doctors/search/?specialization=CARDIOLOGY
→ Returns all cardiologists

GET /api/doctors/search/?name=amit&specialization=CARDIOLOGY
→ Returns cardiologists whose names contain "amit"
```

### Patient Search (`GET /api/patients/search/`)

**Query Parameters:**
- `q` (required) - Search query

**Behavior:**
- Search query is mandatory
- Searches patient full name and email

**Examples:**
```
GET /api/patients/search/?q=tushar
GET /api/patients/search/?q=gmail
```

**Invalid Request:**
```
GET /api/patients/search/
→ Error: "Search query is required"
```

---

## Authentication Module

### 1. Register User

**Endpoint:** `POST /api/auth/register/`

**Authentication Required:** No

**Description:** Creates a new user account.

**Request Body:**
```json
{
  "email": "patient@example.com",
  "password": "password123",
  "role": "PATIENT"
}
```

**Allowed Roles:**
- `PATIENT`
- `DOCTOR`

**Success Response (201):**
```json
{
  "message": "User registered successfully"
}
```

**Error Response (400):**
```json
{
  "email": ["user with this email already exists."]
}
```

---

### 2. Login User

**Endpoint:** `POST /api/auth/login/`

**Authentication Required:** No

**Description:** Authenticates user and returns JWT tokens.

**Request Body:**
```json
{
  "email": "patient@example.com",
  "password": "password123"
}
```

**Success Response (200):**
```json
{
  "access": "jwt_access_token",
  "refresh": "jwt_refresh_token",
  "role": "PATIENT",
  "email": "patient@example.com"
}
```

**Error Response (400):**
```json
{
  "non_field_errors": ["Invalid credentials"]
}
```

---

### 3. Get Current User

**Endpoint:** `GET /api/auth/me/`

**Authentication Required:** Yes

**Description:** Returns currently logged-in user information.

**Success Response (200):**
```json
{
  "id": 1,
  "email": "patient@example.com",
  "role": "PATIENT"
}
```

**Error Response (401):**
```json
{
  "detail": "Authentication credentials were not provided."
}
```

---

## Patients Module

### 1. Create Patient Profile

**Endpoint:** `POST /api/patients/profile/`

**Authentication Required:** Yes

**Allowed Role:** `PATIENT`

**Description:** Creates a patient profile for the authenticated patient.

**Request Body:**
```json
{
  "full_name": "Tushar Gupta",
  "date_of_birth": "2005-01-01",
  "gender": "MALE",
  "blood_group": "B+",
  "phone_number": "9876543210",
  "address": "Mumbai, India",
  "emergency_contact": "9876543211"
}
```

**Success Response (201):**
```json
{
  "id": 1,
  "full_name": "Tushar Gupta",
  "date_of_birth": "2005-01-01",
  "gender": "MALE",
  "blood_group": "B+",
  "phone_number": "9876543210",
  "address": "Mumbai, India",
  "emergency_contact": "9876543211"
}
```

**Error Responses:**
- **(403)** Only patients can create profiles
- **(400)** Profile already exists

---

### 2. View Own Patient Profile

**Endpoint:** `GET /api/patients/profile/`

**Authentication Required:** Yes

**Allowed Role:** `PATIENT`

**Description:** Returns the currently logged-in patient's profile.

**Success Response (200):**
```json
{
  "id": 1,
  "full_name": "Tushar Gupta",
  "date_of_birth": "2005-01-01",
  "gender": "MALE",
  "blood_group": "B+",
  "phone_number": "9876543210",
  "address": "Mumbai, India",
  "emergency_contact": "9876543211"
}
```

**Error Response (404):**
```json
{
  "error": "Profile not found"
}
```

---

### 3. Search Patients

**Endpoint:** `GET /api/patients/search/?q=<search_term>`

**Authentication Required:** Yes

**Allowed Role:** `DOCTOR`

**Description:** Allows doctors to search patients by full name or email.

**Query Parameters:**
- `q` (required) - Search query

**Success Response (200):**
```json
[
  {
    "id": 1,
    "full_name": "Tushar Gupta",
    "email": "tushar@gmail.com"
  }
]
```

**Error Responses:**
- **(400)** Search query is required
- **(403)** Only doctors can search patients

---

### 4. View Patient Profile (Doctor Access)

**Endpoint:** `GET /api/patients/<patient_id>/`

**Authentication Required:** Yes

**Allowed Role:** `DOCTOR`

**Description:** Allows a doctor to view a patient's profile only if the patient has approved access.

**Success Response (200):**
```json
{
  "id": 1,
  "full_name": "Tushar Gupta",
  "date_of_birth": "2005-01-01",
  "gender": "MALE",
  "blood_group": "B+",
  "phone_number": "9876543210",
  "address": "Mumbai, India",
  "emergency_contact": "9876543211"
}
```

**Error Responses:**
- **(403)** Access not granted by patient
- **(403)** Only doctors can view patient profiles
- **(404)** Patient not found

---
## Doctors Module

### 1. Create Doctor Profile

**Endpoint:** `POST /api/doctors/profile/`

**Authentication Required:** Yes

**Allowed Role:** `DOCTOR`

**Description:** Creates a doctor profile for the authenticated doctor.

**Request Body:**
```json
{
  "full_name": "Dr Amit Sharma",
  "specialization": "CARDIOLOGY",
  "hospital_name": "Apollo Hospital",
  "experience_years": 10,
  "phone_number": "9876543210",
  "license_number": "DOC12345",
  "address": "Mumbai, India"
}
```

**Success Response (201):**
```json
{
  "id": 1,
  "full_name": "Dr Amit Sharma",
  "specialization": "CARDIOLOGY",
  "hospital_name": "Apollo Hospital",
  "experience_years": 10,
  "phone_number": "9876543210",
  "license_number": "DOC12345",
  "address": "Mumbai, India"
}
```

**Error Responses:**
- **(403)** Only doctors can create profiles
- **(400)** Profile already exists

---

### 2. View Own Doctor Profile

**Endpoint:** `GET /api/doctors/profile/`

**Authentication Required:** Yes

**Allowed Role:** `DOCTOR`

**Description:** Returns the currently logged-in doctor's profile.

**Success Response (200):**
```json
{
  "id": 1,
  "full_name": "Dr Amit Sharma",
  "specialization": "CARDIOLOGY",
  "hospital_name": "Apollo Hospital",
  "experience_years": 10,
  "phone_number": "9876543210",
  "license_number": "DOC12345",
  "address": "Mumbai, India"
}
```

**Error Response (404):**
```json
{
  "error": "Profile not found"
}
```

---

### 3. Search Doctors

**Endpoint:** `GET /api/doctors/search/`

**Authentication Required:** Yes

**Allowed Role:** `PATIENT`

**Description:** Allows patients to search doctors by name, specialization, or both.

**Query Parameters:**
- `name` (optional) - Filter by doctor name
- `specialization` (optional) - Filter by specialization

**Search Examples:**

```
GET /api/doctors/search/?name=amit
→ Returns doctors whose names contain "amit"

GET /api/doctors/search/?specialization=CARDIOLOGY
→ Returns all cardiologists

GET /api/doctors/search/?name=amit&specialization=CARDIOLOGY
→ Returns cardiologists whose names contain "amit"
```

**Success Response (200):**
```json
[
  {
    "id": 1,
    "full_name": "Dr Amit Sharma",
    "specialization": "CARDIOLOGY",
    "hospital_name": "Apollo Hospital",
    "experience_years": 10
  }
]
```

**Error Response (403):**
```json
{
  "error": "Only patients can search doctors"
}
```

---

## Allowed Specialization Values

```
GENERAL
CARDIOLOGY
DERMATOLOGY
NEUROLOGY
ORTHOPEDICS
PEDIATRICS
```

---

## Access Requests Module

### Overview

Access Requests are the core security mechanism of MediVault. Doctors cannot directly view patient medical information. A doctor must first send an access request that the patient (or an authorized emergency contact) can approve, reject, or revoke.

Only after approval can a doctor access patient records.

### Access Request Status Values

```
PENDING
APPROVED
REJECTED
REVOKED
```

---

### 1. Send Access Request

**Endpoint:** `POST /api/access-requests/`

**Authentication Required:** Yes

**Allowed Role:** `DOCTOR`

**Description:** Allows a doctor to send an access request to a patient.

**Request Body:**
```json
{
  "patient": 1
}
```

**Success Response (201):**
```json
{
  "id": 1,
  "patient": 1,
  "doctor": 1,
  "status": "PENDING"
}
```

**Error Responses:**
- **(400)** Request already exists
- **(403)** Only doctors can send requests

---

### 2. View Incoming Access Requests

**Endpoint:** `GET /api/access-requests/`

**Authentication Required:** Yes

**Allowed Role:** `PATIENT`

**Description:** Returns all access requests received by the authenticated patient.

**Success Response (200):**
```json
[
  {
    "id": 1,
    "patient": 1,
    "doctor": 1,
    "status": "PENDING",
    "created_at": "2026-06-20T10:00:00Z"
  }
]
```

**Error Response (403):**
```json
{
  "error": "Only patients can view requests"
}
```

---

### 3. Approve Access Request

**Endpoint:** `PATCH /api/access-requests/<request_id>/`

**Authentication Required:** Yes

**Allowed Roles:**
- `PATIENT`
- `EMERGENCY CONTACT`

**Description:** Approves a doctor's access request. Once approved, the doctor can access patient medical records.

**Request Body:**
```json
{
  "status": "APPROVED"
}
```

**Success Response (200):**
```json
{
  "id": 1,
  "status": "APPROVED"
}
```

---

### 4. Reject Access Request

**Endpoint:** `PATCH /api/access-requests/<request_id>/`

**Authentication Required:** Yes

**Allowed Roles:**
- `PATIENT`
- `EMERGENCY CONTACT`

**Description:** Rejects a doctor's access request. The doctor will not receive access.

**Request Body:**
```json
{
  "status": "REJECTED"
}
```

**Success Response (200):**
```json
{
  "id": 1,
  "status": "REJECTED"
}
```

---

### 5. Revoke Doctor Access

**Endpoint:** `PATCH /api/access-requests/<request_id>/`

**Authentication Required:** Yes

**Allowed Roles:**
- `PATIENT`
- `EMERGENCY CONTACT`

**Description:** Revokes previously approved doctor access. The doctor immediately loses access to patient records.

**Request Body:**
```json
{
  "status": "REVOKED"
}
```

**Success Response (200):**
```json
{
  "id": 1,
  "status": "REVOKED"
}
```

---

### Access Request Validation Rules

| Scenario | Error Message |
|----------|---------------|
| Invalid status | `"Invalid status"` |
| Request already in same state | `"Request is already APPROVED"` |
| Trying to revoke before approval | `"Only approved access can be revoked"` |
| Trying to approve rejected/revoked request | `"A new access request must be created"` |
| Unauthorized user | `"You are not authorized"` |
| Request not found | `"Request not found"` |

---

### 6. Doctor Access History

**Endpoint:** `GET /api/access-requests/history/`

**Authentication Required:** Yes

**Allowed Role:** `DOCTOR`

**Description:** Returns all access requests created by the authenticated doctor. Includes pending, approved, rejected, and revoked requests.

**Success Response (200):**
```json
[
  {
    "id": 1,
    "patient_id": 1,
    "patient_name": "Tushar Gupta",
    "status": "APPROVED",
    "created_at": "2026-06-20T10:00:00Z",
    "approved_at": "2026-06-20T10:05:00Z",
    "ended_at": null
  }
]
```

**Error Response (403):**
```json
{
  "error": "Only doctors can view access history"
}
```

---

## Emergency Contacts Module

### Overview

Emergency Contacts allow patients to nominate trusted users who can manage doctor access requests during emergencies.

**Emergency Contacts can:**
- Approve doctor access requests
- Reject doctor access requests
- Revoke doctor access

**Emergency Contacts cannot:**
- Edit patient records
- Upload reports
- Upload prescriptions

### Relation Values

```
FATHER
MOTHER
BROTHER
SISTER
SPOUSE
FRIEND
OTHER
```

### Removal Request Status Values

```
PENDING
APPROVED
REJECTED
```

---

### 1. Send Emergency Contact Request

**Endpoint:** `POST /api/emergency-contacts/request/`

**Authentication Required:** Yes

**Allowed Role:** `PATIENT`

**Description:** Patient sends a request to another registered user asking them to become an emergency contact.

**Request Body:**
```json
{
  "email": "father@example.com",
  "relation": "FATHER"
}
```

**Success Response (201):**
```json
{
  "id": 1,
  "relation": "FATHER",
  "status": "PENDING"
}
```

**Error Responses:**
- `"User not found"`
- `"You cannot add yourself"`
- `"Emergency contact already exists"`
- `"Request already pending"`

---

### 2. View Incoming Emergency Contact Requests

**Endpoint:** `GET /api/emergency-contacts/request/`

**Authentication Required:** Yes

**Description:** Returns pending emergency contact requests received by the current user.

**Success Response (200):**
```json
[
  {
    "id": 1,
    "patient_name": "Tushar Gupta",
    "relation": "FATHER",
    "status": "PENDING"
  }
]
```

---

### 3. Accept Emergency Contact Request

**Endpoint:** `PATCH /api/emergency-contacts/request/<request_id>/`

**Authentication Required:** Yes

**Description:** Accepts emergency contact request and creates the emergency contact relationship.

**Request Body:**
```json
{
  "status": "ACCEPTED"
}
```

**Success Response (200):**
```json
{
  "id": 1,
  "status": "ACCEPTED"
}
```

---

### 4. Reject Emergency Contact Request

**Endpoint:** `PATCH /api/emergency-contacts/request/<request_id>/`

**Authentication Required:** Yes

**Description:** Rejects an emergency contact request.

**Request Body:**
```json
{
  "status": "REJECTED"
}
```

**Success Response (200):**
```json
{
  "id": 1,
  "status": "REJECTED"
}
```

---

### 5. View Emergency Contacts

**Endpoint:** `GET /api/emergency-contacts/`

**Authentication Required:** Yes

**Description:** Returns both your emergency contacts and patients who added you as emergency contact.

**Success Response (200):**
```json
{
  "my_emergency_contacts": [
    {
      "id": 1,
      "email": "father@example.com",
      "relation": "FATHER"
    }
  ],
  "patients_who_added_me": [
    {
      "id": 1,
      "patient_name": "Tushar Gupta",
      "relation": "FATHER"
    }
  ]
}
```

---

### Emergency Contact Removal Flow

Removal is a two-step approval system:

```
Emergency Contact
      ↓
 Removal Request
      ↓
Patient Approves
      ↓
 Contact Removed
```

Emergency contacts cannot directly remove themselves. Instead, they request removal and the patient must approve it.

---

### 6. Request Removal

**Endpoint:** `POST /api/emergency-contacts/remove-request/`

**Authentication Required:** Yes

**Description:** Emergency contact requests to be removed from a patient's profile.

**Request Body:**
```json
{
  "emergency_contact_id": 1
}
```

**Success Response (201):**
```json
{
  "id": 1,
  "status": "PENDING"
}
```

---

### 7. View Removal Requests

**Endpoint:** `GET /api/emergency-contacts/remove-request/list/`

**Authentication Required:** Yes

**Allowed Role:** `PATIENT`

**Description:** Returns all pending removal requests for the patient.

**Success Response (200):**
```json
[
  {
    "id": 1,
    "contact_name": "John Doe",
    "status": "PENDING"
  }
]
```

---

### 8. Approve Removal Request

**Endpoint:** `PATCH /api/emergency-contacts/remove-request/<request_id>/`

**Authentication Required:** Yes

**Description:** Approves and removes the emergency contact from patient profile.

**Request Body:**
```json
{
  "status": "APPROVED"
}
```

**Success Response (200):**
```json
{
  "id": 1,
  "status": "APPROVED"
}
```

---

### 9. Reject Removal Request

**Endpoint:** `PATCH /api/emergency-contacts/remove-request/<request_id>/`

**Authentication Required:** Yes

**Description:** Rejects the removal request and keeps the emergency contact.

**Request Body:**
```json
{
  "status": "REJECTED"
}
```

**Success Response (200):**
```json
{
  "id": 1,
  "status": "REJECTED"
}
```

---

### 10. Directly Remove Emergency Contact

**Endpoint:** `DELETE /api/emergency-contacts/<emergency_contact_id>/`

**Authentication Required:** Yes

**Allowed Role:** `PATIENT`

**Description:** Patient can directly remove an emergency contact without approval.

**Success Response (200):**
```json
{
  "message": "Emergency contact removed"
}
```

---

## Prescriptions Module

### Overview

Prescriptions are created by doctors for patients. Doctors can create prescriptions only if the patient has granted access.

**Patients can:**
- View all prescriptions written for them

**Doctors can:**
- Create prescriptions for approved patients
- View prescriptions they created
- View prescriptions of patients who granted access

---

### 1. Create Prescription

**Endpoint:** `POST /api/prescriptions/`

**Authentication Required:** Yes

**Allowed Role:** `DOCTOR`

**Description:** Creates a prescription for a patient. Doctor must have approved access.

**Request Body:**
```json
{
  "patient": 1,
  "title": "Fever Medication",
  "notes": "Take with food"
}
```

**Success Response (201):**
```json
{
  "id": 1,
  "patient": 1,
  "doctor": 1,
  "title": "Fever Medication",
  "notes": "Take with food",
  "file": "prescriptions/prescription_123.pdf",
  "created_at": "2026-06-20T10:00:00Z"
}
```

**Error Responses:**
- **(403)** Only doctors can create prescriptions
- **(403)** Access not granted by patient

---

### 2. View My Prescriptions

**Endpoint:** `GET /api/prescriptions/`

**Authentication Required:** Yes

**Description:** Returns prescriptions based on user role.

**Role-Based Behavior:**

**Doctor:** Returns prescriptions created by the logged-in doctor.

**Patient:** Returns prescriptions belonging to the logged-in patient.

**Success Response (200):**
```json
[
  {
    "id": 1,
    "patient": 1,
    "doctor": 1,
    "title": "Fever Medication",
    "notes": "Take with food",
    "file": "prescriptions/prescription_123.pdf",
    "created_at": "2026-06-20T10:00:00Z"
  }
]
```

**Error Response (400):**
```json
{
  "error": "Invalid role"
}
```

---

### 3. View Prescriptions Of A Specific Patient

**Endpoint:** `GET /api/prescriptions/patient/<patient_id>/`

**Authentication Required:** Yes

**Allowed Role:** `DOCTOR`

**Description:** Returns prescriptions of a specific patient. Doctor must have approved access.

**Success Response (200):**
```json
[
  {
    "id": 1,
    "patient": 1,
    "doctor": 1,
    "title": "Fever Medication",
    "notes": "Take with food",
    "file": "prescriptions/prescription_123.pdf",
    "created_at": "2026-06-20T10:00:00Z"
  }
]
```

**Error Responses:**
- **(403)** Only doctors can view patient prescriptions
- **(403)** Access not granted by patient

---

## Reports Module

### Overview

Reports are medical documents uploaded by patients or doctors.

**Patients can:**
- Upload reports for themselves
- View their own reports

**Doctors can:**
- Upload reports only if the patient has granted access
- View reports of patients who granted access

---

### 1. Upload Report

**Endpoint:** `POST /api/reports/`

**Authentication Required:** Yes

**Allowed Roles:**
- `PATIENT`
- `DOCTOR`

**Description:** Uploads a medical report.

#### Patient Upload

Patients can upload reports for themselves without requiring access.

**Request Body:**
```json
{
  "report_type": "BLOOD_TEST",
  "title": "Blood Test Report"
}
```

#### Doctor Upload

Doctors can upload reports for a patient only if access is approved.

**Request Body:**
```json
{
  "patient": 1,
  "report_type": "BLOOD_TEST",
  "title": "Blood Test Report"
}
```

**Success Response (201):**
```json
{
  "id": 1,
  "patient": 1,
  "uploaded_by_patient": false,
  "uploaded_by_doctor": true,
  "doctor": 1,
  "report_type": "BLOOD_TEST",
  "title": "Blood Test Report",
  "file": "reports/report_456.pdf",
  "uploaded_at": "2026-06-20T10:00:00Z"
}
```

**Error Responses:**
- **(403)** Access not granted by patient (doctor upload)
- **(400)** Invalid role

---

### 2. View My Reports

**Endpoint:** `GET /api/reports/`

**Authentication Required:** Yes

**Description:** Returns reports based on user role.

**Role-Based Behavior:**

**Patient:** Returns reports belonging to the logged-in patient (uploaded by self or doctors).

**Doctor:** Returns reports uploaded by the logged-in doctor.

**Success Response (200):**
```json
[
  {
    "id": 1,
    "patient": 1,
    "uploaded_by_patient": true,
    "uploaded_by_doctor": false,
    "doctor": null,
    "report_type": "BLOOD_TEST",
    "title": "Blood Test Report",
    "file": "reports/report_456.pdf",
    "uploaded_at": "2026-06-20T10:00:00Z"
  }
]
```

**Error Response (400):**
```json
{
  "error": "Invalid role"
}
```

---

### 3. View Reports Of A Specific Patient

**Endpoint:** `GET /api/reports/patient/<patient_id>/`

**Authentication Required:** Yes

**Allowed Role:** `DOCTOR`

**Success Response (200):**
```json
[
  {
    "id": 1,
    "patient": 1,
    "uploaded_by_patient": false,
    "uploaded_by_doctor": true,
    "doctor": 1,
    "report_type": "BLOOD_TEST",
    "title": "Blood Test Report",
    "file": "reports/report_456.pdf",
    "uploaded_at": "2026-06-20T10:00:00Z"
  }
]
```

**Error Responses:**
- **(403)** Only doctors can view patient reports
- **(403)** Access not granted by patient
- **(404)** Patient not found

---

## Allowed Report Type Values

```
BLOOD_TEST
MRI
XRAY
CT_SCAN
ECG
OTHER
```

---

## Additional Notes

- All datetime fields use ISO 8601 format (UTC timezone)
- Status codes follow standard HTTP conventions
- Error responses may include additional field-level validation errors
- All endpoints are rate-limited to prevent abuse
- Authentication tokens expire after a configured duration
- Refresh tokens can be used to obtain new access tokens
