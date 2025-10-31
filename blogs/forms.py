from django import forms
from .models import Blog,AreaBlog,CityBlog

class CreateBlog(forms.ModelForm):
    class Meta:
        model = Blog
        fields = "__all__"



class UpdateBlogForm(forms.ModelForm):
    class Meta:
        model = Blog
        fields = ["title","body"]




class CreateAreaBlog(forms.ModelForm):
    class Meta:
        model = AreaBlog
        fields = "__all__"

class UpdateAreaForm(forms.ModelForm):
    class Meta:
        model = AreaBlog
        fields = "__all__"

class CreateCityBlog(forms.ModelForm):
    class Meta:
        model = CityBlog
        fields = "__all__"



class UpdateCityForm(forms.ModelForm):
    class Meta:
        model = CityBlog
        fields = "__all__"