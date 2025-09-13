# from django.shortcuts import HttpResponse
# from django.shortcuts import render,redirect
# from home.models import Contact
# # from home.models import Contact
# from datetime import datetime
# # Home page view
# def index(request):
#     return render(request,'indax.html')
# def about(request):
#     return render(request, "about.html")
# def services(request):
#     return render(request, "services.html")
# def contact_view(request):
#     if request.method=="POST":
#          name=request.POST.get('name')
#          email=request.POST.get('email')
#          phone=request.POST.get('phone')
#          desc=request.POST.get('desc','')
#          contact=Contact(name=name,email=email,phone=phone,desc=desc, date=datetime.today())
#          contact.save()
#       return redirect("contact")

#     return render(request, "contact.html")
from django.shortcuts import render, redirect
from home.models import Contact, Order   # ✅ keep both
from datetime import datetime

def index(request):
    return render(request, "indax.html")

def about(request):
    return render(request, "about.html")

def services(request):
    if request.method == "POST":
        customer_name = request.POST.get('customer_name')
        customer_email = request.POST.get('customer_email')
        food_item = request.POST.get('food_item')
        price = request.POST.get('price')

        # ✅ Save order
        order = Order(
            customer_name=customer_name,
            customer_email=customer_email,
            food_item=food_item,
            price=float(price)  # make sure it's a number
        )
        order.save()

        # ✅ Redirect back to services page (no thank_you error)
        return redirect("services")

    return render(request, "services.html")

def contact_view(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        desc = request.POST.get('desc', '')

        contact = Contact(
            name=name,
            email=email,
            phone=phone,
            desc=desc,
            date=datetime.today()
        )
        contact.save()

        return redirect("contact")

    return render(request, "contact.html")
