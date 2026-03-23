from django.shortcuts import render,redirect
from . import models
from .forms import Image
from django.http  import HttpResponse,JsonResponse
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import login,authenticate,logout
# Create your views here.
def main(request):
    contacts = models.Contact.objects.all()
    context={
        "contacts" : contacts
    }
    return render(request,'main.html',context)
def login(request):
    return render(request,'login.html')
def add(request):
    return render(request,'AddContact.html')
def contact(request):
    # if request.method == 'POST':
    #     form = Image(request.POST, request.FILES)
    # if form.is_valid():
    #     form.save()
    #     img_obj = form.instance
    first_name = request.POST.get('first_name')
    last_name = request.POST.get('last_name')
    email = request.POST.get('email')
    phone = request.POST.get('phone')
    address = request.POST.get('address')
    models.Contact.objects.create(first_name=first_name,last_name=last_name,email=email,phone=phone,address=address)
    messages.success(request,'Contact Created Succesfully')
    return redirect(main)
def edit(request , id):
    data = models.Contact.objects.all()
    contact=models.Contact.objects.get(id=id)
    context ={
        "contact" : contact,
        "data" : data
    }
    return render(request,'edit.html', context)
def edited(request,id):
    name = request.POST.get('first_name')
    last_name = request.POST.get('last_name')
    email = request.POST.get('email')
    phone = request.POST.get('phone')
    address = request.POST.get('address')
    if name is not None and name != "":
        models.Contact.objects.filter(id=id).update(first_name=name)
    if last_name is not None and last_name != "":
        models.Contact.objects.filter(id=id).update(last_name=last_name)
    if email is not None and email != "":
        models.Contact.objects.filter(id=id).update(email=email)
    if phone is not None and phone != "":
        models.Contact.objects.filter(id=id).update(phone=phone)
    if address is not None and address != "":    
        models.Contact.objects.filter(id=id).update(address=address)
    
    return redirect(main)

def del_contact(request,id):
    contact=models.Contact.objects.get(id=id)
    contact.delete()
    return redirect(main)
def search(request):
    return render(request,'search.html')
def search_c(request):
    q = request.GET.get('q','')
    if q is not None:
        contacts =  models.Contact.objects.filter(first_name__contains=q)
        contacts =  models.Contact.objects.filter(last_name__contains=q)
    else:
       contacts = models.Contact.objects.all()
    context = {
        "contacts" : contacts
        
               }


    return render(request,'search.html', context)    
def signin(request):
    if request.method=='POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        if password =='': 
            messages.error(request,'password cannot be empty')
        elif username =='':
            messages.error(request,'username cannot be empty')
        else:
            users = authenticate(request, username=username, password=password)
            if users is None:
                messages.error(request,'User Could not be found')
            else:
                login(request , users)  
                messages.success(request,"Logged In...") 
                return redirect(main)
def signup(request):
    if request.method =='POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        print (username)
        user = User.objects.filter(username=username).exists()
        if user:
            messages.error(request,'Username Already exists')
        elif email =='':
            messages.error(request,'Email cannot be empty')
        elif password =='': 
            messages.error(request,'password cannot be empty')
        elif username =='':
            messages.error(request,'username cannot be empty')
        elif username and email and password:
            User.objects.create_user(username=username,email=email,password=password)  
            messages.success(request,'User Created!')
   
    return redirect(login)             
  
