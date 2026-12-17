from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.db.models import F
from django.http import HttpResponse
from django.shortcuts import redirect
from django.shortcuts import render, get_object_or_404
from .models import Movie, Theatre, Show, Booking
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import UserCreationForm
from django.views.decorators.http import require_POST

# Create your views here.
def home(request):
    movies = Movie.objects.all()

    return render(request,'Ticketapp/home.html',{
        'movies':movies
    })

# def movie_detail(request, movie_id):
#     movie = get_object_or_404(Movie, id=movie_id)

#     shows = Show.objects.filter(movie=movie).select_related('theatre')

#     return render (request, 'Ticketapp/movie_detail.html',{
#         'movie':movie,
#         'shows':shows
#     })

def movie_detail(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id)
    shows = Show.objects.filter(movie=movie)

    return render(request, 'Ticketapp/movie_detail.html', {
        'movie': movie,
        'shows': shows
    })




def theatre_selection(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id)

    shows = Show.objects.filter(movie=movie).select_related('theatre')

    return render(request,'Ticketapp/theatre.html',{
        'movie':movie,
        'shows':shows
    })

# @login_required
# def select_seats(request, show_id):
    print("VIEW FUNCTION ENTERED")
    print("METHOD:",request.method)
    print("POST DATA:",request.POST)
    show = get_object_or_404(Show, id=show_id)

    if request.method == 'POST':
        print("POST REQUEST RECEIVED")
        raw_seats = request.POST.getlist('seats')
        print("RAW SEATS:", raw_seats)
        seats = [''.join(seat.split()) for seat in raw_seats]
        print("CLEAN SEATS:",seats)
    

        if not seats :
            return render (request, 'Ticketapp/seats.html',{

                'show':show,
                'error':'Please select atleast one seat.'
            })
    if len(seats) != len(set(seats)):
        return HttpResponse("Invalid seat selection.")

        valid_seats = {
            f"{row}{number}"
            for row in "ABCDE"
            for number in range(1,11)
        }
        print("VALID SEATS:", valid_seats)
        print("SELECTES SEATS:",seats)
        if not set(seats).issubset(valid_seats):
            print("SEAT VALIDATION FAILED")
            return HttpResponse("Invalid seat Selection.")
            print("PASSED SEAT VALIDATION")
        with transaction.atomic():
            booked = Booking.objects.select_for_update().filter(show=show)
            already_booked =set() 
        for booking in booked:
            already_booked.update(booking.selected_seats.split(','))    
        if already_booked.intersection(seats):
            print("Selected Seats:",seats)
            print("Already booked:", already_booked)
            print("Common seats:",already_booked.intersection(seats))
            return render(request, 'Ticketapp/seats.html',{
                        'show':show,
                        'error':'Some sets have already been booked.'
                    })
            print("PASSED BOOKING CHECK")
            total = len(seats) * show.ticket_price
            print("ABOUT TO CREATE BOOKING")
            booking = Booking.objects.create(
                user = request.user,
                show=show,
                selected_seats=','.join(seats),
                total_price=total
            )
            print("BOOKING ACTUALLY CREATED:",booking.id)
            print("TOTAL BOOKINGS:",Booking.objects.count())
        return redirect('booking_confirmation',booking.id)
    return render (request,'Ticketapp/seats.html',{'show':show})


@login_required
def select_seats(request, show_id):
    print("VIEW FUNCTION ENTERED")
    print("METHOD:", request.method)

    show = get_object_or_404(Show, id=show_id)

    if request.method == 'POST':

        print("POST REQUEST RECEIVED")

        raw_seats = request.POST.getlist('seats')
        seats = [''.join(seat.split()) for seat in raw_seats]

        print("CLEAN SEATS:", seats)

        if not seats:
            return render(request, 'Ticketapp/seats.html', {
                'show': show,
                'error': 'Please select at least one seat.'
            })

        if len(seats) != len(set(seats)):
            return HttpResponse("Invalid seat selection.")

        valid_seats = {
            f"{row}{number}"
            for row in "ABCDE"
            for number in range(1, 11)
        }

        if not set(seats).issubset(valid_seats):
            return HttpResponse("Invalid Seat Selection.")

        print("PASSED SEAT VALIDATION")

        with transaction.atomic():

            booked = Booking.objects.select_for_update().filter(show=show)

            already_booked = set()

            for booking in booked:
                already_booked.update(
                    booking.selected_seats.split(',')
                )

            if already_booked.intersection(seats):
                return render(request, 'Ticketapp/seats.html', {
                    'show': show,
                    'error': 'Some seats have already been booked.'
                })

            total = len(seats) * show.ticket_price

            print("ABOUT TO CREATE BOOKING")

            # booking = Booking.objects.create(
            #     user=request.user,
            #     show=show,
            #     selected_seats=','.join(seats),
            #     total_price=total
            # )
            booking = Booking.objects.create(
                user=request.user,
                show=show,
                selected_seats=",".join(seats),
                total_price=total,
                payment_status='PENDING'
            )
            print("BOOKING ACTUALLY CREATED:", booking.id)
            print("TOTAL BOOKINGS:", Booking.objects.count())

        # return redirect('booking_confirmation', booking.id)
        return redirect('payment', booking_id=booking.id)

    # This handles normal GET requests
    return render(request, 'Ticketapp/seats.html', {
        'show': show
    })



@login_required
# def booking_confirmation(request, booking_id):
    # booking = get_object_or_404(
    #     Booking,
    #     id=booking_id,
    #     user=request.user
    # )
    # return render(request,'Ticketapp/confirmation.html',{'booking':booking})

@login_required
# def booking_confirmation(request, booking_id):
#     booking = get_object_or_404(
#         Booking,
#         id=booking_id,
#         user=request.user
#     )

#     return render(request, 'Ticketapp/confirmation.html', {
#         'booking': booking
#     })
@login_required
def booking_confirmation(request, booking_id):

    booking = get_object_or_404(
        Booking,
        id=booking_id,
        user=request.user,
        payment_status='SUCCESS'
    )

    return render(request, 'Ticketapp/confirmation.html', {
    'booking': booking
})

def register(request):

    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')

    else:
        form = UserCreationForm()

    return render(request, 'Ticketapp/register.html', {
        'form': form
    })

# def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
        else:
            form = UserCreationForm()
    return render(request, 'Ticketapp/register.html', {'form': form})
            
def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username =username,
            password = password
        )
        if user is not None:
            login(request, user)
            return redirect('home')
        return render(request, 'Ticketapp/login.html',{
            'error':'Invalid username or password.'
        })
    return render(request,'Ticketapp/login.html')

def user_logout(request):
    logout(request)
    return redirect('home')

@login_required
def my_bookings(request):
    bookings = Booking.objects.filter(user=request.user).select_related(
    'show__movie',
    'show__theatre'
)
    return render(request,'Ticketapp/my_bookings.html',{
        'bookings':bookings
    })




@login_required
def payment(request, booking_id):

    booking = get_object_or_404(
        Booking,
        id=booking_id,
        user=request.user
    )

    if booking.payment_status == 'SUCCESS':
        return redirect(
            'booking_confirmation',
            booking_id=booking.id
        )

    return render(request, 'Ticketapp/payment.html', {
        'booking': booking
    })

@login_required
@require_POST
def payment_success(request, booking_id):

    booking = get_object_or_404(
        Booking,
        id=booking_id,
        user=request.user
    )

    if booking.payment_status == 'PENDING':
        booking.payment_status = 'SUCCESS'
        booking.save()

    return redirect(
        'booking_confirmation',
        booking_id=booking.id
    )