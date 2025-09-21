from django import forms
from .models import Customer, Product
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm, PasswordChangeForm



class RegisterForm(forms.ModelForm):

    class Meta:
        model = Customer
        fields = ['username', 'first_name', 'last_name', 'email', 'password']


    def save(self, commit=True):
        user = super().save(commit)    
        user.set_password(self.cleaned_data['password'])
        user.save()

        return user
    

    username = forms.CharField(widget=forms.TextInput(attrs={
        'placeholder': 'Username'
    }))

    first_name = forms.CharField(widget=forms.TextInput(attrs={
        'placeholder': "First Name"
    }))
    last_name = forms.CharField(widget=forms.TextInput(attrs={
        'placeholder': "Last Name"
    }))
    email = forms.CharField(widget=forms.EmailInput(attrs={
        'placeholder': "Email"
    }))
    password = forms.CharField(widget=forms.PasswordInput(attrs={
        'placeholder': "password"
    }))



# class RegisterForm(UserCreationForm):
#     class Meta:
#         model = Customer
#         fields = ['username', 'first_name', 'last_name', 'email', 'password']

#     # def clean(self):
#     #     email = self.cleaned_data.get('email')
#     #     print(f"vvvvvvvvvvvvvvvvvvvvvvvvvvv   {email}   vvvvvvvvvvvvvvvvvvvvvvvvvvvvv")
#     #     if Customer.objects.filter(email=email).exists():
#     #         raise forms.ValidationError("This email is already signed up!")
#     #     return email



class LoginForm(AuthenticationForm):
        username = forms.CharField(label='Username')


class ProductFrom(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'price', 'brand']

    name = forms.CharField(widget=forms.TextInput(attrs={
        'placeholder': "Name"
    }))

    price = forms.DecimalField(widget=forms.NumberInput(attrs={
        'placeholder': 'Price'
    }))
    brand = forms.CharField(widget=forms.TextInput(attrs={
        'placeholder': 'Brand'
    }))





class PasswordChangingForm(PasswordChangeForm):
    old_password = forms.CharField(
        widget=forms.PasswordInput(attrs={"placeholder": "Old password"}),
    )
    new_password2 = forms.CharField(
        widget=forms.PasswordInput(attrs={'placeholder': 'New password (again)'}),
    )
    