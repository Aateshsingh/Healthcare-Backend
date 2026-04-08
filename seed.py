import os
import django

# Setup Django Environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'healthcare_backend.settings')
django.setup()

from api.models import CustomUser, Doctor, Patient, PatientDoctorMapping

def seed_real_data():
    print("Clearing old dummy data (raw data)...")
    PatientDoctorMapping.objects.all().delete()
    Patient.objects.all().delete()
    Doctor.objects.all().delete()
    CustomUser.objects.exclude(is_superuser=True).delete()

    print("Seeding realistic healthcare data...")
    
    # 1. Create a Professional Base User
    user, created = CustomUser.objects.get_or_create(
        email='hospital_admin@apollohospitals.com',
        defaults={'name': 'Apollo Admin System'}
    )
    if created:
        user.set_password('Admin@123')
        user.save()
        print(f"✅ Created Head User: {user.email}")

    # 2. Create Realistic Doctors
    doc1 = Doctor.objects.create(
        name='Aman Verma', specialization='Neurologist', contact='+91-9876543210', email='aman.verma@apollohospitals.com'
    )
    doc2 = Doctor.objects.create(
        name='Priya Sharma', specialization='Cardiologist', contact='+91-9876543211', email='priya.sharma@apollohospitals.com'
    )
    doc3 = Doctor.objects.create(
        name='Rajesh Kumar', specialization='Orthopedics', contact='+91-9876543212', email='rajesh.k@apollohospitals.com'
    )
    print(f"✅ Doctors present: {doc1.name}, {doc2.name}, {doc3.name}")

    # 3. Create Realistic Patients
    pat1 = Patient.objects.create(
        name='Ramesh Gupta', contact='+91-9988776655', address='Sector 14, Gurgaon', created_by=user, date_of_birth='1975-08-12', gender='Male'
    )
    pat2 = Patient.objects.create(
        name='Sunita Yadav', contact='+91-9988776654', address='Vasant Kunj, New Delhi', created_by=user, date_of_birth='1982-03-24', gender='Female'
    )
    pat3 = Patient.objects.create(
        name='Karan Singh', contact='+91-9988776653', address='Andheri West, Mumbai', created_by=user, date_of_birth='1995-11-05', gender='Male'
    )
    print(f"✅ Patients present: {pat1.name}, {pat2.name}, {pat3.name}")

    # 4. Create Mappings
    PatientDoctorMapping.objects.create(patient=pat1, doctor=doc2) # Ramesh to Cardiologist
    PatientDoctorMapping.objects.create(patient=pat2, doctor=doc1) # Sunita to Neurologist
    PatientDoctorMapping.objects.create(patient=pat3, doctor=doc3) # Karan to Orthopedics
    PatientDoctorMapping.objects.create(patient=pat1, doctor=doc1) # Ramesh also needs Neurologist
    
    print(f"✅ Real medical mappings assigned successfully!")

    print("\n\n=== VERIFIED HOSPITAL DATABASE SUMMARY ===")
    print("DOCTORS:")
    for d in Doctor.objects.all():
        print(f"  - Dr. {d.name} ({d.specialization}) | {d.email}")
    
    print("\nPATIENTS:")
    for p in Patient.objects.all():
        print(f"  - {p.name} | {p.address}")

    print("\nPATIENT <-> DOCTOR SECURE MAPPINGS:")
    for m in PatientDoctorMapping.objects.all():
        print(f"  - {m.patient.name} is being treated by Dr. {m.doctor.name} ({m.doctor.specialization})")
    
if __name__ == '__main__':
    seed_real_data()
