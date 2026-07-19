from django import forms
from .models import User, Post


class PostForm(forms.ModelForm):

    class Meta:
        model = Post
        fields = ['photo', 'description']
        widgets = {
            'description': forms.Textarea(
                attrs={'rows': 3, 'placeholder': "Post haqida yozing..."}
            ),
        }


class EditProfileForm(forms.ModelForm):

    class Meta:
        model = User
        fields = ['avatar', 'full_name', 'username', 'bio']
        widgets = {
            'bio': forms.Textarea(attrs={'rows': 3}),
        }


class RegisterForm(forms.ModelForm):
    confirm_password = forms.CharField(widget=forms.PasswordInput)
    
    class Meta:
        model = User
        fields = ['full_name', 'username', 'password', 'confirm_password']
        

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        confirm_pass = cleaned_data.get('confirm_password')
            
        if password != confirm_pass:
            raise forms.ValidationError("Parollar mos emas!")
            
        return cleaned_data
        
