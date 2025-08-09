from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from .forms import RegisterForm, BookingForm
from .models import Room, Booking, Hotel


def login_view(request):
    context = {}
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('dashboard')
        else:
            context['error'] = 'Invalid username or password'
    return render(request, 'hotel_app/login.html', context)

def logout_view(request):
    logout(request)
    return redirect('login')


def register_view(request):
    form = RegisterForm()
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = User.objects.create_user(
                username=form.cleaned_data['username'],
                email=form.cleaned_data['email'],
                password=form.cleaned_data['password1']
            )
            login(request, user)
            return redirect('dashboard')
    return render(request, 'hotel_app/register.html', {'form': form})


@login_required
def dashboard_view(request):
    hotels = Hotel.objects.all()
    return render(request, 'hotel_app/dashboard.html')


@login_required
def room_list(request):
    hotels = Hotel.objects.prefetch_related('rooms').all()
    return render(request, 'hotel_app/room_list.html', {'hotels': hotels})


@login_required
def book_room(request, room_id):
    room = get_object_or_404(Room, id=room_id)
    
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            # Check if room is already booked for selected dates
            existing_booking = Booking.objects.filter(
                room=room,
                check_in__lt=form.cleaned_data['check_out'],
                check_out__gt=form.cleaned_data['check_in']
            ).exists()

            if existing_booking:
                form.add_error(None, "This room is already booked for the selected dates.")
            else:
                booking = form.save(commit=False)
                booking.user = request.user
                booking.room = room
                nights = (booking.check_out - booking.check_in).days
                booking.total_price = nights * room.price
                booking.save()
                room.status = 'booked'
                room.save()
                return redirect('booking_history')
    else:
        form = BookingForm()
    return render(request, 'hotel_app/booking_form.html', {'form': form, 'room': room})


@login_required
def booking_history(request):
    bookings = Booking.objects.filter(user=request.user).order_by('-check_in')
    return render(request, 'hotel_app/booking_history.html', {'bookings': bookings})


@staff_member_required
def staff_dashboard(request):
    all_bookings = Booking.objects.select_related('user', 'room').order_by('-check_in')
    return render(request, 'hotel_app/staff_dashboard.html', {'bookings': all_bookings})
