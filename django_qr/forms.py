from django import forms


class QRCodeFrom(forms.Form):
    restaurant_name = forms.CharField(
        max_length = 100, label='Name',
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter the Name'
        })

    )
    url = forms.URLField(
        max_length=200, label = 'Menu URL',
        widget=forms.URLInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter the URL' 
        })
    )