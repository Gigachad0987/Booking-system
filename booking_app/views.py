from django.shortcuts import render, redirect
from booking_app.models import Room, Booking
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
def Room_list(request):
    rooms = Room.objects.all()
    context = {
        "Rooms": rooms,
    }
    return render(request=request, template_name="Rooms.html", context=context)
def Searsh_Rooms(request):
    if request.method == 'GET':
        rooms = Room.objects.all()
        context = {
            "Rooms": rooms,
        }   
        return render(request=request, template_name="Search_Rooms.html", context=context)
    else:
        start_date = request.POST.get("Date_start")
        end_date = request.POST.get("Date_end")
        capacity = request.POST.get("Capacity")
        min_price = request.POST.get("Min_Price")
        max_price = request.POST.get("Max_Price")
        category = request.POST.get("Category")
        rooms = Room.objects.all()
        rooms = rooms.exclude(Bookings__start_date__lt=end_date, Bookings__end_date__gt=start_date) 
        if capacity:
            rooms = rooms.filter(copacity=capacity)
        if min_price:
            rooms = rooms.filter(price__gte=float(min_price))
        if max_price:
            rooms = rooms.filter(price__lte=float(max_price))
        if category:
            rooms = rooms.filter(category=category)
        context = {
            "Rooms": rooms,
            "Capacity": capacity,
            "Min_Price": min_price,
            "Max_Price": max_price,
            "Start_Date": start_date,
            "End_Date": end_date,
        }   
        return render(request=request, template_name="Search_Rooms.html", context=context)
def book_room(request):
    if request.method == 'GET':
        room_id = request.GET.get("id")
        start_date = request.GET.get("startdate")
        end_date = request.GET.get("enddate")
        room = Room.objects.get(id=room_id)
        context = {
            "Room": room,
            "Start_Date": start_date,
            "End_Date": end_date,
        }
        return render(request=request, template_name="Room_Detail.html", context=context)
    else:
        room_id = request.POST.get("Room_id")
        start_date = request.POST.get("Date_start")
        end_date = request.POST.get("Date_end")
        room = Room.objects.get(id=room_id)
        context = {
            "Room": room,
            "Start_Date": start_date,
            "End_Date": end_date,
        }
        if start_date > end_date:
            return render(request=request, template_name="Room_Detail.html", context=context)
        if Booking.objects.filter(room=room, start_date__lt=end_date, end_date__gt=start_date).exists():
            return render(request=request, template_name="Room_Detail.html", context=context)
        booking = Booking.objects.create(user=request.user, room=room, start_date=start_date, end_date=end_date)
        return render(request, template_name="Success.html", context={'booking': booking})
def user_logout(request):
    logout(request)
    return redirect("Search_Rooms")
def user_login(request):
    if request.method == "GET":
        form = AuthenticationForm()
        return render(request, template_name="Login.html", context={"form": form})
    else:
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get("username")
            password = form.cleaned_data.get("password")
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect("Search_Rooms")
            else:
                return render(request, template_name="Login.html", context={"form": form})
        else:
            return render(request, template_name="Login.html", context={"form": form})
        
def user_register(request):
    if request.method == "GET":
        form = UserCreationForm()
        return render(request, template_name="Register.html", context={"form": form})
    else:
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("Search_Rooms")
        else:
            return render(request, template_name="Register.html", context={"form": form})
        
def user_bookings(request):
    bookings = Booking.objects.filter(user=request.user)
    return render(request, template_name='Booking_History.html', context={"bookings": bookings})

def about_us(request):
    return render(request, template_name='About_As.html')
