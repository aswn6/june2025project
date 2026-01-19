import datetime

from django.shortcuts import render,redirect
from travelapp.models import tripdb
from django.core.files.storage import FileSystemStorage
from django.utils.datastructures import MultiValueDictKeyError
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login
from Webapp.models import contactusdb
from django.contrib import messages

# Create your views here.
def index(request):
    trips=tripdb.objects.count()
    date=datetime.datetime.now()
    total_trips=tripdb.objects.count()
    return render(request,"index.html",{'date':date,'trips':trips,'total_trips':total_trips})

def category(request):
    return render(request,"category.html")

def save_category(request):
    if request.method=="POST":
        a=request.POST.get('trip_title')
        b=request.POST.get('trip_destination')
        c=request.POST.get('trip_price')
        d=request.POST.get('trip_mode')
        e=request.POST.get('trip_duration')
        f=request.POST.get('trip_date')
        g=request.POST.get('trip_note')
        h=request.FILES.get('trip_img')
        obj=tripdb(title=a,destination=b,price=c,mode=d,duration=e,trip_date=f,
                   description=g,trip_imgs=h)
        obj.save()
        messages.success(request,"New trip added to database.")
        return redirect(category)

def display_category(request):
    trip=tripdb.objects.all()
    return render(request,"display_category.html",{'trip':trip})

def edit_category(request,t_id):
    trips=tripdb.objects.get(id=t_id)
    return render(request,"edit_category.html",{'trips':trips})

def update_category(request,trp_id):
    if request.method=="POST":
        a = request.POST.get('trip_title')
        b = request.POST.get('trip_destination')
        c = request.POST.get('trip_price')
        d = request.POST.get('trip_mode')
        e = request.POST.get('trip_duration')
        f = request.POST.get('trip_date')
        g = request.POST.get('trip_note')
        try:
            trip_imgs = request.FILES['trip_img']
            fs = FileSystemStorage()
            file = fs.save(trip_imgs.name,trip_imgs)
        except MultiValueDictKeyError:
            file = tripdb.objects.get(id=trp_id).trip_imgs
        tripdb.objects.filter(id=trp_id).update(title=a, destination=b, price=c, mode=d, duration=e, trip_date=f,
                     description=g, trip_imgs=file)
        return redirect(display_category)

def delete_category(request,trip_id):
    data=tripdb.objects.filter(id=trip_id)
    data.delete()
    messages.success(request, "category deleted!")
    return redirect(display_category)

def admin_login(request):
    messages.success(request, "logged in successfully")
    return render(request,"admin_login.html")

def admin_login_page(request):
    if request.method=="POST":
        un=request.POST.get('username')
        pswd=request.POST.get('password')
        if User.objects.filter(username__contains=un).exists():
            data=authenticate(username=un,password=pswd)
            if data is not None:
                login(request,data)
                request.session['username']=un
                request.session['password']=pswd
                return redirect(index)
            else:
                return redirect(admin_login)
        else:
            return redirect(admin_login)

def admin_logout(request):
    del request.session['username']
    del request.session['password']
    return redirect(admin_login)



