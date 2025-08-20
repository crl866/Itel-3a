# signup/views.py
from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import User

def signup_view(request):
    if request.method == 'POST':
        # Get data from the form
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        username = request.POST.get('username')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        date_of_birth = request.POST.get('date_of_birth')
        gender = request.POST.get('gender')

        # Simple validation (you'd want more robust validation in a real app)
        if password != confirm_password:
            return HttpResponse("Passwords do not match!")

        # Create a new User object
        try:
            User.objects.create(
                first_name=first_name,
                last_name=last_name,
                email=email,
                username=username,
                password=password, # In a real app, hash this password!
                confirm_password=confirm_password, # Again, typically not stored directly
                date_of_birth=date_of_birth,
                gender=gender
            )
            return HttpResponse("Signup successful! You can now log in (conceptually).")
        except Exception as e:
            return HttpResponse(f"Error during signup: {e}")
    else:
        # For GET request, display the signup form
        return render(request, 'signup_form.html')