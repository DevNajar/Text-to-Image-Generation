from django.shortcuts import render, redirect
from django.contrib import messages
from users.models import UserRegistrationModel

# ======================================================
# ADMIN AUTH HELPER
# ======================================================

def is_admin_logged_in(request):
    return request.session.get('admin_logged_in', False)

# ======================================================
# ADMIN LOGIN
# ======================================================

def AdminLoginCheck(request):
    if request.method == 'POST':
        loginid = request.POST.get('loginid')
        pswd = request.POST.get('pswd')

        # TEMP SIMPLE ADMIN LOGIN (INTERVIEW SAFE)
        if loginid == 'admin' and pswd == 'admin':
            request.session['admin_logged_in'] = True
            request.session['admin_user'] = loginid
            return redirect('AdminHome')

        messages.error(request, 'Invalid admin credentials')

    return render(request, 'AdminLogin.html')

# ======================================================
# ADMIN HOME
# ======================================================

from users.models import UserRegistrationModel

def AdminHome(request):
    total_users = UserRegistrationModel.objects.count()
    activated_users = UserRegistrationModel.objects.filter(status='activated').count()
    pending_users = UserRegistrationModel.objects.filter(status='waiting').count()

    context = {
        'total_users': total_users,
        'activated_users': activated_users,
        'pending_users': pending_users,
    }

    return render(request, 'admins/AdminHome.html', context)

# ======================================================
# VIEW REGISTERED USERS
# ======================================================

def RegisterUsersView(request):
    if not is_admin_logged_in(request):
        return redirect('AdminLogin')

    users = UserRegistrationModel.objects.all()
    return render(request, 'admins/viewregisterusers.html', {'data': users})

# ======================================================
# ACTIVATE USER
# ======================================================

def ActivaUsers(request):
    if not is_admin_logged_in(request):
        return redirect('AdminLogin')

    uid = request.GET.get('uid')
    if uid:
        UserRegistrationModel.objects.filter(id=uid).update(status='activated')
        messages.success(request, 'User activated successfully')

    return redirect('RegisterUsersView')

# ======================================================
# DEACTIVATE USER
# ======================================================

def DeactivateUser(request):
    if not is_admin_logged_in(request):
        return redirect('AdminLogin')

    uid = request.GET.get('uid')
    if uid:
        UserRegistrationModel.objects.filter(id=uid).update(status='waiting')
        messages.success(request, 'User deactivated successfully')

    return redirect('RegisterUsersView')


# ======================================================
# DELETE USER
# ======================================================

def DeleteUsers(request):
    if not is_admin_logged_in(request):
        return redirect('AdminLogin')

    uid = request.GET.get('uid')
    if uid:
        UserRegistrationModel.objects.filter(id=uid).delete()
        messages.success(request, 'User deleted successfully')

    return redirect('RegisterUsersView')

# ======================================================
# ADMIN LOGOUT (OPTIONAL BUT RECOMMENDED)
# ======================================================

def AdminLogout(request):
    request.session.flush()
    return redirect('AdminLogin')
