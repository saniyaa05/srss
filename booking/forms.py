from django import forms
from .models import Booking, Room  # Модельдерді дұрыс импорттау

# Жаңа брондау қосу формасы
class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['room', 'guest_name', 'check_in', 'check_out']

# Бөлмелерді бағасы бойынша іздеу формасы
class RoomSearchForm(forms.Form):
    max_price = forms.DecimalField(required=False, label="Максималды баға")