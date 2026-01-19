from django.shortcuts import render,redirect
from django.template.defaultfilters import title

from travelapp.models import tripdb
from Webapp.models import contactusdb,registrationDb,cartdb,ordersdb
from travelapp.views import category
from django.contrib import messages
import razorpay


# Create your views here.
def home_page(request):
    category=tripdb.objects.all()

    cart_total = 0
    uname = request.session.get('username')
    if uname:
        cart_total = cartdb.objects.filter(c_username=uname).count()
    return render(request,"home_page.html",{'category':category,'cart_total':cart_total})

def about(request):
    return render(request,"about.html")

def contact(request):
    return render(request,"contact.html")

def popular_destinations(request):
    category = tripdb.objects.all()
    return render(request,"popular_destinations.html",{'category':category})

def checkout(request):
    trp = cartdb.objects.filter(c_username=request.session['username'])

    # cart count
    cart_total = 0
    uname = request.session.get('username')
    if uname:
        cart_total = cartdb.objects.filter(c_username=uname).count()

    # calculating total amount
    sub_total = 0
    delivery_charge = 0
    total_amount = 0

    for i in trp:
        sub_total += i.total_price
        if sub_total >= 500:
            delivery_charge = 500
        else:
            delivery_charge = 100
        total_amount = sub_total + delivery_charge
    return render(request,"checkout.html",{'trp':trp,'cart_total':cart_total,'sub_total':sub_total,
                                       'delivery_charge':delivery_charge,'total_amount':total_amount})

def filtered(request,trip_id):
    trip=tripdb.objects.filter(mode=trip_id)
    return render(request,"filtered.html",{'trip':trip})

def single_page(request,trp_id):
    trips=tripdb.objects.get(id=trp_id)
    return render(request,"single_page.html",{'trips':trips})

def sign_in(request):
    return render(request,"sign_in.html")

def sign_up(request):
    return render(request,"sign_up.html")

def save_signup(request):
    if request.method=="POST":
        a=request.POST.get('s_username')
        b=request.POST.get('s_email')
        c=request.POST.get('s_password')
        d=request.POST.get('s_pass')
        obj=registrationDb(username=a,email=b,password=c,confirm_pass=d)
        if registrationDb.objects.filter(username=a).exists():
            #alert username already exists
            return redirect(sign_up)
        elif registrationDb.objects.filter(email=b).exists():
            #alert email already exists
            return redirect(sign_up)
        else:
            obj.save()
            return redirect(sign_in)

def user_login(request):
    if request.method=="POST":
        un=request.POST.get('username')
        pswd=request.POST.get('password')
        if registrationDb.objects.filter(username=un,password=pswd).exists():
            request.session['username']=un
            request.session['password']=pswd
            return redirect(home_page)
        else:
            return redirect(sign_in)
    else:
        return redirect(sign_in)

def user_logout(request):
    del request.session['username']
    del request.session['password']
    return redirect(home_page)

def save_contact(request):
    if request.method=="POST":
        a=request.POST.get('name')
        b=request.POST.get('email')
        c=request.POST.get('subject')
        d=request.POST.get('message')
        obj=contactusdb(Name=a,Email=b,Subject=c,Message=d)
        obj.save()
        return redirect(contact)



def save_cart(request):
    if request.method=="POST":
        a=request.POST.get('People')
        b=request.POST.get('totalamount')
        c=request.POST.get('title')
        d=request.POST.get('Price')
        e=request.POST.get('Username')
        trip=tripdb.objects.filter(title=c).first()
        img=trip.trip_imgs if trip else None
        obj=cartdb(people=a,total_price=b,trip_title=c,price=d,c_username=e,cart_img=img)
        obj.save()
        return redirect(home_page)


def cart_page(request):
    trp=cartdb.objects.filter(c_username=request.session['username'])

    #cart count
    cart_total=0
    uname=request.session.get('username')
    if uname:
        cart_total=cartdb.objects.filter(c_username=uname).count()

    #calculating total amount
    sub_total=0
    delivery_charge=0
    total_amount=0

    for i in trp:
        sub_total+=i.total_price
        if sub_total>=500:
            delivery_charge=500
        else:
            delivery_charge=100
        total_amount=sub_total+delivery_charge

    return render(request,"cart.html",{'trp':trp,'cart_total':cart_total,'sub_total':sub_total,
                                       'delivery_charge':delivery_charge,'total_amount':total_amount})

def delete_cart(request,cart_id):
    cart_item=cartdb.objects.filter(id=cart_id)
    cart_item.delete()
    return redirect(cart_page)

def save_checkout(request):
    if request.method=="POST":
        a=request.POST.get('name')
        b=request.POST.get('email')
        c=request.POST.get('phone')
        d=request.POST.get('city')
        e=request.POST.get('zipcode')
        f=request.POST.get('payment')
        g=request.POST.get('total')
        obj=ordersdb(fullname=a,email=b,ph_num=c,city=d,zip_code=e,
                     payment_mode=f,t_price=g)
        obj.save()
        return redirect(payment_page)

def payment_page(request):
    category = tripdb.objects.all()
    trp = cartdb.objects.filter(c_username=request.session['username'])

    # cart count
    cart_total = 0
    uname = request.session.get('username')
    if uname:
        cart_total = cartdb.objects.filter(c_username=uname).count()

    customer = ordersdb.objects.order_by('-id').first()

    payy = customer.t_price
    amount = int(payy * 100)
    payy_str = str(amount)

    if request.method == "POST":
        order_currency = 'INR'
        client = razorpay.Client(auth=('rzp_test_0ib0jPwwZ7I1lT', 'VjHNO5zKeKxz8PYe7VnzwxMR'))
        payment = client.order.create({'amount': amount, 'currency': order_currency})

    return render(request,"payment_page.html",{'trp':trp,'cart_total':cart_total,
                                               'category':category,'payy_str':payy_str})

