from django import forms

class CardForm(forms.Form):
    card_number = forms.CharField(
        label="Card Number",
        max_length=16,
        min_length=16,
        widget=forms.TextInput(attrs={'placeholder': '•••• •••• •••• ••••', 'class': 'w-full p-5 border-black border-2 focus:outline-none'}),
        help_text="Enter a 16-digit fake card number."
    )
    card_holder_name = forms.CharField(
        label="Card Holder Name",
        max_length=100,
        widget=forms.TextInput(attrs={'class': 'w-full p-5 border-black border-2 focus:outline-none'}),
        help_text="Enter the name on the card."
    )
    expiry_month = forms.ChoiceField(
        label="Expiry Month",
        choices=[(str(i).zfill(2), str(i).zfill(2)) for i in range(1, 13)],
        widget=forms.Select(attrs={'class': 'w-full p-5 border-black border-2 focus:outline-none'}),
        help_text="Select the expiry month."
    )
    expiry_year = forms.ChoiceField(
        label="Expiry Year",
        choices=[(str(i), str(i)) for i in range(2024, 2035)], # Adjust years as needed
        widget=forms.Select(attrs={'class': 'w-full p-5 border-black border-2 focus:outline-none'}),
        help_text="Select the expiry year."
    )
    cvc = forms.CharField(
        label="CVC",
        max_length=3,
        min_length=3,
        widget=forms.TextInput(attrs={'placeholder': '•••', 'class': 'w-full p-5 border-black border-2 focus:outline-none'}),
        help_text="Enter the 3-digit CVC code."
    )

from django_countries.fields import CountryField
from django_countries.widgets import CountrySelectWidget



class ShippingCountryForm(forms.Form):
    country = CountryField(blank=False).formfield(
        required=True,
        widget=CountrySelectWidget(attrs={
            'class': 'w-full p-5 border-black border-2 focus:outline-none'
        })
    )
    