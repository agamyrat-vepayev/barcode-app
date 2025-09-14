from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse
from .models import Lg205Items, Lg205Unitbarcode

def product_list(request):
    name_query = request.GET.get('name')
    barcode_query = request.GET.get('barcode')

    products = []

    if name_query:
        products = Lg205Items.objects.filter(name__icontains=name_query)
    elif barcode_query:
        try:
            unit = Lg205Unitbarcode.objects.get(barcode=barcode_query)
            return redirect('product_parameter', logicalref=unit.itemref.logicalref)
        except Lg205Unitbarcode.DoesNotExist:
            products = []

    if not name_query and not barcode_query:
        products = Lg205Items.objects.all()

    return render(request, "product_list.html", {
        "products": products,
        "name_query": name_query or "",
        "barcode_query": barcode_query or "",
    })


def product_parameter(request, logicalref):
    product = get_object_or_404(Lg205Items, logicalref=logicalref)

    if request.method == "POST":
        parameter_number = request.POST.get("number")
        url = f"{reverse('product_detail', kwargs={'logicalref': logicalref})}?number={parameter_number}"
        return redirect(url)
    
    return render(request, "product_param.html", {"product": product})


def product_detail(request, logicalref):
    product = get_object_or_404(Lg205Items, logicalref=logicalref)
    parameter_number = request.GET.get("number")
    return render(request, "product_detail.html", {
        "product": product,
        "parameter_number": parameter_number
    })
