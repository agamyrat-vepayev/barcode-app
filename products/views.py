from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse
from django.contrib import messages # Import messages
from .models import Lg205Items, Lg205Unitbarcode

def product_list(request):
    name_query_str = request.GET.get('name') # Renamed to avoid confusion
    barcode_query = request.GET.get('barcode')
    product_logicalref = request.GET.get('product_logicalref')

    products = [] # Initialize products as an empty list

    if name_query_str: # Check if a name search string was provided
        products = Lg205Items.objects.filter(name__icontains=name_query_str) # Assign results to 'products'
    elif barcode_query:
        try:
            unit = Lg205Unitbarcode.objects.get(barcode=barcode_query)
            if unit.itemref:
                return redirect('product_parameter', logicalref=unit.itemref.logicalref)
            else:
                messages.error(request, f"Barcode '{barcode_query}' found but not linked to an item.")
        except Lg205Unitbarcode.DoesNotExist:
            messages.error(request, f"Barkodu yok: '{barcode_query}'.")
            
    elif product_logicalref:
        try:
            item = get_object_or_404(Lg205Items, logicalref=product_logicalref)
            if Lg205Unitbarcode.objects.filter(itemref=item).exists():
                return redirect('product_parameter', logicalref=item.logicalref)
            else:
                messages.warning(request, f"'{item.name}' barkodu yok.")
                return redirect('product_list')
        except Lg205Items.DoesNotExist:
            messages.error(request, "Product not found.")
            return redirect('product_list')


    return render(request, "product_list.html", {
        "products": products,
        "name_query": name_query_str or "", # Pass the original search string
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


## Corrected version