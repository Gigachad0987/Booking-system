from django.urls import path
from booking_app import views
urlpatterns = [
    path("", views.Room_list, name='Room_list'),
    path("search_rooms/", views.Searsh_Rooms, name="Search_Rooms"),
    path("Books/", views.book_room, name='Book_Room'),
    path("logout/", views.user_logout, name='Logout'),
    path("login/", views.user_login, name='Login'),
    path("register/", views.user_register, name='Register'),
    path("booking_history/", views.user_bookings, name='Bookings_History'),
    path("about_us/", views.about_us, name='About_Us')
]