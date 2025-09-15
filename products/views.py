# your_app_name/views.py

from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse
from django.contrib import messages
from .models import Lg205Items, Lg205Unitbarcode
from django.http import HttpResponse # Added for direct template rendering

def product_list(request):
    name_query = request.GET.get('name')
    barcode_query = request.GET.get('barcode')
    product_logicalref = request.GET.get('product_logicalref')

    products = []
    initial_modal_product_id = None 

    if name_query:
        products = Lg205Items.objects.filter(name__icontains=name_query)
        
    elif barcode_query:
        try:
            unit = Lg205Unitbarcode.objects.get(barcode=barcode_query)
            if unit.itemref:
                initial_modal_product_id = unit.itemref.logicalref 
            else:
                messages.error(request, f"Barcode '{barcode_query}' found but not linked to an item.")
        except Lg205Unitbarcode.DoesNotExist:
            messages.error(request, f"Barkodu yok: '{barcode_query}'.")
            
    elif product_logicalref:
        try:
            item = get_object_or_404(Lg205Items, logicalref=product_logicalref)
            initial_modal_product_id = item.logicalref
        except Lg205Items.DoesNotExist:
            messages.error(request, "Product not found.")
    
    return render(request, "product_list.html", {
        "products": products,
        "name_query": name_query or "",
        "barcode_query": barcode_query or "",
        "initial_modal_product_id": initial_modal_product_id, 
    })


def product_parameter(request, logicalref):
    # This view is now primarily accessed via AJAX to get modal content,
    # but still handles POST for form submission.
    try:
        product = get_object_or_404(Lg205Items, logicalref=logicalref)
    except Lg205Items.DoesNotExist:
        # If product not found during AJAX, return a simple error message
        return HttpResponse("Product not found.", status=404)

    if request.method == "POST":
        parameter_number = request.POST.get("number")
        if not parameter_number:
            messages.error(request, "Parameter number is required.")
            # If invalid post, you might want to re-render the modal content with error
            # For simplicity, we'll let the product_detail handle validation or assume
            # the form is client-side validated.
            return render(request, "product_param.html", {"product": product, "error_message": "Parameter required."})
            
        url = f"{reverse('product_detail', kwargs={'logicalref': logicalref})}?number={parameter_number}"
        return redirect(url)
    
    # For GET requests (AJAX to load modal content)
    return render(request, "product_param.html", {"product": product})


def product_detail(request, logicalref):
    product = get_object_or_404(Lg205Items, logicalref=logicalref)
    parameter_number = request.GET.get("number")
    return render(request, "product_detail.html", {
        "product": product,
        "parameter_number": parameter_number
    })