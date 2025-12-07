from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import LeaveRequest, Profile
from datetime import date


def signup_view(request):
    if request.method == 'POST':
        u = request.POST['username']
        e = request.POST['email']
        p = request.POST['password']
        r = request.POST.get('role', 'student')
        b = request.POST.get('branch', None)
        s = request.POST.get('section', None)

        if User.objects.filter(username=u).exists():
            return render(request, 'signup.html', {'error': 'Username already exists! Choose another.'})



        
        if r == 'admin' and Profile.objects.filter(role='admin').exists():
            return render(request, 'signup.html', {'error': 'An Admin already exists! Only one Admin is allowed.'})

        
        if r == 'hod' and Profile.objects.filter(role='hod', branch=b).exists():
            return render(request, 'signup.html', {'error': f'HOD for branch {b} already exists!'})
        if r == 'teacher' and Profile.objects.filter(role='teacher', branch=b , section=s).exists():
            return render(request, 'signup.html', {'error': f'teacher for branch {b} , section{s} already exists!'})
        
        if r == 'admin':
            b, s = None, None
        elif r == 'hod':
            s = None


        user = User.objects.create_user(username=u, email=e, password=p)
        Profile.objects.create(user=user, role=r, branch=b, section=s)

        return redirect('login')
    return render(request, 'signup.html')

def login_view(request):
    if request.method == 'POST':
        u = request.POST['username']
        p = request.POST['password']
        user = authenticate(username=u, password=p)

        if user:
            login(request, user)

            try:
                profile = user.profile
            except Profile.DoesNotExist:
                return render(request, 'login.html', {'error': ' No profile found for this user'})

            
            if profile.role == 'student':
                return redirect('student_panel')
            elif profile.role == 'teacher':
                return redirect('teacher_panel')
            elif profile.role == 'hod':
                return redirect('hod_panel')
            elif profile.role == 'admin':
                return redirect('admin_panel')
            else:
                return render(request, 'login.html', {'error': 'Unknown role'})
        else:
            return render(request, 'login.html', {'error': ' Invalid username or password'})

    
    return render(request, 'login.html')
def logout_view(request):
    logout(request)
    return redirect('login')



@login_required
def apply_view(request):
    if request.user.profile.role != 'student':
        return redirect('login')

    if request.method == 'POST':
        from_date = request.POST['from_date']
        to_date = request.POST['to_date']
        reason = request.POST['reason']

        
        from_date_obj = date.fromisoformat(from_date)
        to_date_obj = date.fromisoformat(to_date)
        today = date.today()
        current_year = today.year

        
        if not from_date or not to_date or not reason.strip():
            return render(request, 'apply.html', {'error': ' All fields are required.'})

    
        if from_date_obj > to_date_obj:
            return render(request, 'apply.html', {'error': ' From-Date cannot be after To-Date.'})

        
        if from_date_obj < today or to_date_obj < today:
            return render(request, 'apply.html', {'error': ' You cannot apply for past dates.'})

        
        if from_date_obj.year != current_year or to_date_obj.year != current_year:
            return render(request, 'apply.html', {
                'error': f' You can only apply for leaves in {current_year}.'
            })


        LeaveRequest.objects.create(
            student=request.user,
            from_date=from_date,
            to_date=to_date,
            reason=reason
        )
        return redirect('history')

    return render(request, 'apply.html')


@login_required
def history_view(request):
    if request.user.profile.role != 'student':
        return redirect('login')
    leaves = LeaveRequest.objects.filter(student=request.user).order_by('-created_at')
    return render(request, 'history.html', {'leaves': leaves})

@login_required
def student_panel_view(request):
    if request.user.profile.role != 'student':
        return redirect('login')
        
    return redirect('teacher_panel')
    return render(request, 'student.html')


@login_required
def teacher_panel_view(request):
    if request.user.profile.role != 'teacher':
        return redirect('login')

    teacher_profile = request.user.profile

    # Show only pending teacher leaves
    pending_leaves = LeaveRequest.objects.filter(
        student__profile__branch=teacher_profile.branch,
        student__profile__section=teacher_profile.section,
        status='Pending Teacher'
    ).order_by('-created_at')

    # Show leaves with HOD status
    hod_processed_leaves = LeaveRequest.objects.filter(
        student__profile__branch=teacher_profile.branch,
        student__profile__section=teacher_profile.section
    ).exclude(status='Pending Teacher').order_by('-created_at')

    if request.method == 'POST':
        leave = get_object_or_404(LeaveRequest, pk=request.POST['id'])
        action = request.POST.get('action')

        leave.teacher = request.user

        if action == 'approve':
            leave.status = "Pending HOD"
        else:
            leave.status = "Rejected by Teacher"

        leave.save()
        return redirect('teacher_panel')

    return render(request, 'teacher.html', {
        'pending_leaves': pending_leaves,
        'hod_processed_leaves': hod_processed_leaves
    })


@login_required
def hod_panel_view(request):
    if request.user.profile.role != 'hod':
        return redirect('login')

    hod_profile = request.user.profile

    # Show only Pending HOD leaves
    pending_leaves = LeaveRequest.objects.filter(
        student__profile__branch=hod_profile.branch,
        status='Pending HOD'
    ).order_by('-created_at')

    # Show all leaves for viewing
    all_leaves = LeaveRequest.objects.filter(
        student__profile__branch=hod_profile.branch
    ).order_by('-created_at')

    if request.method == 'POST':
        leave = get_object_or_404(LeaveRequest, pk=request.POST['id'])
        action = request.POST.get('action')

        leave.hod = request.user

        if action == 'approve':
            leave.status = "Approved by HOD"
        else:
            leave.status = "Rejected by HOD"

        leave.save()
        return redirect('hod_panel')

    return render(request, 'hod.html', {
        'pending_leaves': pending_leaves,
        'all_leaves': all_leaves
    })
    
@login_required
def admin_panel_view(request):
    if request.user.profile.role != 'admin':
        return redirect('login')
    leaves = LeaveRequest.objects.all().order_by('-created_at')
    return render(request, 'admin.html', {'leaves': leaves})
@login_required
def student_panel_view(request):
    if request.user.profile.role != 'student':
        return redirect('login')

    return render(request, 'student.html') 

# Create your views here.
