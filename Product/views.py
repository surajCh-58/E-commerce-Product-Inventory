from django.shortcuts import *
from .models import *
from . forms import *

def InsertEdit(request,pk=None):
    instance=get_object_or_404(Product,id=pk) if pk else None
    if request.method=="POST":
        form=ProductForm(request.POST,instance=instance)
        if form.is_valid():
            form.save()
            return redirect("allproducts")
    else:
        form=ProductForm(instance=instance)
    return render(request,"InsertEdit.html",{'form':form})
def DeleteRecord(request,pk):
    record=get_object_or_404(Product,id=pk)
    if request.method=="POST":
        record.delete()
        return redirect("allproducts")
    else:
        return render(request,"ConfirmDelete.html",{'record':record})
def AllProduct(request):

    products=Product.objects.select_related('brand').all()
    minp=request.GET.get("minprice","")
    maxp=request.GET.get("maxprice","")

    if minp:
        products=products.filter(price__gte=minp)
    if maxp:
        products=products.filter(price__lte=maxp)
    
    return render(request,"AllProducts.html",{'records':products})