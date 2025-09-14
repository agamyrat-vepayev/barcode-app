from django.shortcuts import render, get_object_or_404
from .models import Lg205Items
from django.db.models import Q  

def product_list(request):
    query = request.GET.get('q')  
    if query:
        products = Lg205Items.objects.filter(
            Q(name__icontains=query) | Q(code__icontains=query)
        )
    else:
        products = Lg205Items.objects.all()
    return render(request, "product_list.html", {"products": products, "query": query})

def product_detail(request, logicalref):
    product = get_object_or_404(Lg205Items, logicalref=logicalref)
    return render(request, "product_detail.html", {"product": product})
