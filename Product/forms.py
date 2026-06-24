from django import forms
from . models import *

class ProductForm(forms.ModelForm):
    class Meta:
        model=Product
        fields=['brand','name','price','description']
        labels={
            'brand':'Select Brand',
            'name':'Enter Product Name',
            'price':'Enter Price',
            'description':'Enter Description'
        }
        widgets={
            'brand':forms.Select(),
            'name':forms.TextInput(attrs={'placeholder':'Enter name..'}),
            'price':forms.TextInput(attrs={'placeholder':'Enter Price'}),
            'description':forms.Textarea(attrs={'placeholder':'Enter description'})
        }
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        common_class="form-control"
        self.fields['brand'].empty_label="select brand"

        for field in self.fields.values():
            field.widget.attrs.update({'class':common_class})