from django.urls import path
from .import views

urlpatterns = [
    path('',views.home,name='home'),
    path('movie/<int:movie_id>/',views.movie_detail,name='movie_details'),
    path('theatres/<int:movie_id>/',views.theatre_selection,name='theatre_selection'),
    path('seats/<int:show_id>/',views.select_seats,name='select_seats'),
    path('confirmation/<int:booking_id>/',views.booking_confirmation,name='booking_confirmation'),
    path('register/',views.register,name='register'),
    path('login/',views.user_login,name='login'),
    path('logout/',views.user_logout,name='logout'),
    path('my-bookings/',views.my_bookings,name='my_bookings'),
    path('payment/<int:booking_id>/',views.payment,name='payment'),
    path('payment-success/<int:booking_id>/',views.payment_success,name='payment_success'),
]