from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from .models import Room, Booking
from .forms import BookingForm

def home(request):
    return render(request, 'home.html')

def room_list(request):
    rooms = Room.objects.all()
    # Логикалық элемент: Баға бойынша фильтрация
    max_price = request.GET.get('max_price')
    if max_price:
        rooms = rooms.filter(price_per_night__lte=max_price)
    return render(request, 'room_list.html', {'rooms': rooms})

def room_detail(request, pk):
    room = get_object_or_404(Room, pk=pk)
    return render(request, 'room_detail.html', {'room': room})

def add_booking(request):
    if request.method == "POST":
        form = BookingForm(request.POST)
        if form.is_valid():
            form.save() # Дерекқорға сақтау
            return redirect('room_list')
    else:
        form = BookingForm()
    return render(request, 'add_booking.html', {'form': form})