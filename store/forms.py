from django import forms
from django.contrib.auth.forms import SetPasswordForm
from django.contrib.auth.models import User 
from store.models import Profile


class ChangePasswordForm(SetPasswordForm):
	class Meta:
		model = User
		fields = ['new_password1', 'new_password2']

	def __init__(self, *args, **kwargs):
		super(ChangePasswordForm, self).__init__(*args, **kwargs)

		self.fields['new_password1'].widget.attrs['class'] = 'form-control login__input '
		self.fields['new_password1'].widget.attrs['placeholder'] = 'Password'
		self.fields['new_password1'].label = ''
		self.fields['new_password1'].help_text = '<ul class="form-text text-muted small"><li>Your password can\'t be too similar to your other personal information.</li><li>Your password must contain at least 8 characters.</li><li>Your password can\'t be a commonly used password.</li><li>Your password can\'t be entirely numeric.</li></ul>'

		self.fields['new_password2'].widget.attrs['class'] = 'form-control login__input'
		self.fields['new_password2'].widget.attrs['placeholder'] = 'Confirm Password'
		self.fields['new_password2'].label = ''
		self.fields['new_password2'].help_text = '<span class="form-text text-muted"><small>Enter the same password as before, for verification.</small></span>'
		
"""     def clean_new_password2(self):
        # Custom validation can be added here
        password1 = self.cleaned_data.get('new_password1')
        password2 = self.cleaned_data.get('new_password2')
        
        if password1 and password2 and password1 != password2:
            raise forms.ValidationError("The two password fields didn’t match.")
        
        # You can add more custom validations here if needed
        
        return password2 """

class UserInfoForm(forms.ModelForm):
	phone    = forms.CharField(label="", widget=forms.TextInput(attrs={'class':'form-control login__input', 'placeholder':'Phone'}), required=True)
	address1 = forms.CharField(label="", widget=forms.TextInput(attrs={'class':'form-control login__input', 'placeholder':'Address 1'}), required=False)
	address2 = forms.CharField(label="", widget=forms.TextInput(attrs={'class':'form-control login__input', 'placeholder':'Address 2'}), required=False)
	city     = forms.CharField(label="", widget=forms.TextInput(attrs={'class':'form-control login__input', 'placeholder':'City'}), required=False)
	state    = forms.CharField(label="", widget=forms.TextInput(attrs={'class':'form-control login__input', 'placeholder':'State'}), required=False)
	zipcode  = forms.CharField(label="", widget=forms.TextInput(attrs={'class':'form-control login__input', 'placeholder':'Zipcode'}), required=False)
	country  = forms.CharField(label="", widget=forms.TextInput(attrs={'class':'form-control login__input', 'placeholder':'Country'}), required=False)

	class Meta:
		model = Profile
		fields = ('phone', 'address1', 'address2', 'city', 'state', 'zipcode', 'country', )