from django.shortcuts import render, redirect
from .models import User, Patient, EMR
from .otp import generate_otp, verify_otp
from .utils import encrypt_data, decrypt_data, hash_keyword, get_embedding
import json
from sklearn.metrics.pairwise import cosine_similarity


# HOME PAGE
def home(request):
    return render(request, 'home.html')


# SEND OTP
def send_otp(request):
    email = request.POST['email']
    role = request.POST['role']

    try:
        user = User.objects.get(email=email, role=role, is_active=True)
        generate_otp(email)
        request.session['email'] = email
        return render(request, 'verify_otp.html')
    except:
        return render(request, 'home.html', {'error': 'Invalid user'})


# VERIFY OTP
def verify(request):
    otp = request.POST['otp']
    email = request.session.get('email')

    if verify_otp(email, otp):
        user = User.objects.get(email=email)

        if user.role == 'doctor':
            return redirect('doctor_dashboard')
        else:
            return redirect('nurse_dashboard')

    return render(request, 'verify_otp.html', {'error': 'Wrong OTP'})




# PATIENT BOOKING
def patient_booking(request):
    name = request.POST['name']
    problem = request.POST['problem']
    Patient.objects.create(name=name, problem=problem)
    return redirect('home')


# NURSE DASHBOARD
def nurse_dashboard(request):
    patients = Patient.objects.filter(assigned_doctor=None)
    doctors = User.objects.filter(role='doctor')

    return render(request, 'nurse_dashboard.html', {
        'patients': patients,
        'doctors': doctors
    })


def assign_doctor(request):
    patient_id = request.POST['patient_id']
    doctor_id = request.POST['doctor_id']

    patient = Patient.objects.get(id=patient_id)
    doctor = User.objects.get(id=doctor_id)

    patient.assigned_doctor = doctor
    patient.save()

    return redirect('nurse_dashboard')


# DOCTOR DASHBOARD
def doctor_dashboard(request):
    email = request.session.get('email')
    doctor = User.objects.get(email=email)

    patients = Patient.objects.filter(assigned_doctor=doctor)

    return render(request, 'doctor_dashboard.html', {'patients': patients})


def save_emr(request):
    patient_id = request.POST['patient_id']
    data = request.POST['data']

    encrypted = encrypt_data(data)
    keywords = hash_keyword(data)
    embedding = get_embedding(data)

    EMR.objects.create(
        patient_id=patient_id,
        encrypted_data=encrypted,
        keywords_hash=keywords,
        embedding=json.dumps(embedding)
    )

    return redirect('doctor_dashboard')


# SEARCH
def expand_query(query):
    synonyms = {
        "sugar": "diabetes glucose blood sugar",
        "bp": "blood pressure hypertension",
        "tension": "hypertension blood pressure"
    }
    return query + " " + synonyms.get(query.lower(), "")


from .models import SearchLog

def search(request):
    query = request.POST.get('query') or request.GET.get('query')

    if not query:
        return render(request, 'doctor_dashboard.html')

    email = request.session.get('email')
    user = User.objects.get(email=email)

    # 🔥 SAVE LOG
    SearchLog.objects.create(user=user, query=query)

    query_embedding = get_embedding(query)

    results = []
    patients = Patient.objects.filter(assigned_doctor__email=email)

    for emr in EMR.objects.filter(patient__in=patients):
        emb = json.loads(emr.embedding)
        sim = cosine_similarity([query_embedding], [emb])[0][0]

        try:
            # ✅ FIRST decrypt
            decrypted = decrypt_data(emr.encrypted_data)

            # ✅ THEN apply hybrid condition
            if query.lower() in decrypted.lower() or sim > 0.25:

                results.append({
                    'patient': emr.patient.name,
                    'problem': emr.patient.problem,
                    'data': decrypted,
                    'score': round(sim, 2)
                })

        except:
            continue  # skip if decryption fails

    return render(request, 'doctor_dashboard.html', {
        'results': results,
        'patients': patients
    })
    
    
def admin_login_page(request):
    return render(request, 'admin_login.html')


def admin_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        # Default credentials: admin/admin
        if username == 'admin' and password == 'admin':
            request.session['admin_logged_in'] = True
            return redirect('admin_dashboard')
        else:
            return render(request, 'admin_login.html', {'error': 'Invalid username or password'})

    return redirect('admin_login_page')


def admin_dashboard(request):
    # Check if admin is logged in
    if not request.session.get('admin_logged_in'):
        return redirect('admin_login_page')

    doctors = User.objects.filter(role='doctor')
    nurses = User.objects.filter(role='nurse')
    patients = Patient.objects.all()
    emrs = EMR.objects.all()
    logs = SearchLog.objects.all().order_by('-created_at')

    context = {
        'doctors': doctors,
        'nurses': nurses,
        'patients': patients,
        'emrs': emrs,
        'logs': logs,
        'total_doctors': doctors.count(),
        'total_nurses': nurses.count(),
        'total_patients': patients.count(),
    }

    return render(request, 'admin_dashboard.html', context)


def add_user(request):
    if not request.session.get('admin_logged_in'):
        return redirect('admin_login_page')

    if request.method == 'POST':
        name = request.POST['name']
        email = request.POST['email']
        role = request.POST['role']

        User.objects.create(name=name, email=email, role=role)

    return redirect('admin_dashboard')

def revoke_user(request, id):
    if not request.session.get('admin_logged_in'):
        return redirect('admin_login_page')

    user = User.objects.get(id=id)
    user.is_active = False
    user.save()
    return redirect('admin_dashboard')

def activate_user(request, id):
    if not request.session.get('admin_logged_in'):
        return redirect('admin_login_page')

    user = User.objects.get(id=id)
    user.is_active = True
    user.save()
    return redirect('admin_dashboard')

def delete_user(request, id):
    if not request.session.get('admin_logged_in'):
        return redirect('admin_login_page')

    user = User.objects.get(id=id)
    user.delete()
    return redirect('admin_dashboard')

def admin_logout(request):
    request.session.pop('admin_logged_in', None)
    return redirect('home')