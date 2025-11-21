from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request, "home.html")

def products(request):
    my_products = [
        {"name": "Running Shoes", "price": 1200, "image": "images/shoe.jpg"},
        {"name": "Smart Watch", "price": 3500, "image": "images/watch.jpg"},
    ]

    return render(request, "products.html", {"products": my_products})