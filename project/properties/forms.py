from django import forms 
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import User
from . import models
from django.contrib.auth.hashers import make_password


class AddPropertyForm(forms.ModelForm):

    image1 = forms.FileField(required=False,label='add image 1')
    image2 = forms.FileField(required=False,label='add image 2')
    image3 = forms.FileField(required=False,label='add image 3')
    image4 = forms.FileField(required=False,label='add image 4')
    image5 = forms.FileField(required=False,label='add image 5')

    class Meta:

        model=models.Properties
        exclude = ['agent']

    def clean(self):
        cleaned_data = super().clean()
        images = [
            cleaned_data.get('image1'),
            cleaned_data.get('image2'),
            cleaned_data.get('image3'),
            cleaned_data.get('image4'),
            cleaned_data.get('image5'),
        ]
        valid_images = [img for img in images if img]
        if len(valid_images) > 5:
            raise forms.ValidationError('Sorry, you cannot upload more than 5 photos per property.')
        return cleaned_data

    def save(self,commit=True):
        instance = super().save(commit=commit)
        image_fields = ['image1','image2','image3','image4','image5']

        if commit:

            for field_name in image_fields:
                image_file = self.cleaned_data.get(field_name)
                if image_file:
                    models.PropertyImages.objects.create(property=instance,image=image_file)
        return instance





class UpdatePropertyForm(forms.ModelForm):

    image1 = forms.FileField(required=False,label='update image 1')
    image2 = forms.FileField(required=False,label='update image 2')
    image3 = forms.FileField(required=False,label='update image 3')
    image4 = forms.FileField(required=False,label='update image 4')
    image5 = forms.FileField(required=False,label='update image 5')


    class Meta:

        model=models.Properties
        fields='__all__'

    def save(self, commit=True):
        instance = super().save(commit=commit)

        if commit:

            existing_images = list(instance.images.all())

            new_images = [
                self.cleaned_data.get('image1'),
                self.cleaned_data.get('image2'),
                self.cleaned_data.get('image3'),
                self.cleaned_data.get('image4'),
                self.cleaned_data.get('image5'),
            ]

            for i,new_img in enumerate(new_images):

                if new_img:

                    if i < len(existing_images):

                        image_obj = existing_images[i]
                        image_obj.image=new_img
                        image_obj.save()

                    else:

                        models.PropertyImages.objects.create(property=instance,image=new_img)

        
            

        return instance



class UpdateInformation(forms.ModelForm):


    class Meta:
        model=models.CustomUser
        fields=['username','email','phone_number']
        # exclude = ['profile_pic']



