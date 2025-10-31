from django.shortcuts import render, redirect,get_object_or_404
from .models import Blog,AreaBlog,CityBlog
from .forms import CreateBlog, UpdateBlogForm,CreateAreaBlog,UpdateAreaForm,CreateCityBlog,UpdateCityForm
from django.http import HttpResponse


def index(request):
    blogs = Blog.objects.all()
    context = {
        "blogs": blogs
    }
    return render(request, "index.html", context)

def create_blog(request):
    if request.method == "POST":
        form = CreateBlog(request.POST)
        if form.is_valid():
            form.save()
            return redirect('http://127.0.0.1:8000/')
    else:
        form = CreateBlog()

    context = {
        "form": form
    }
    return render(request, "main.html", context)


def update_blog(reguest,id):
    blog = get_object_or_404(Blog,pk=id)


    if reguest.method =='POST':
        form = UpdateBlogForm(reguest.POST,instance=blog)
        if form.is_valid():
            form.save()
            return redirect("http://127.0.0.1:8000/")

    else:
            form = UpdateBlogForm(instance=blog)



    context = {"update_form": form}
    return render (reguest, "update_form_blog.html",context)

def delete_blog(reguest,id):
    try:
        blog = Blog.objects.get(pk=id)
        blog.delete()
    except:
        return HttpResponse("не найден")
    return redirect(reguest,"http://127.0.0.1:8000/")

def about_info_blog(reguest):
    return render(reguest,"about.html")

def area_blog(regust):
    areas = AreaBlog.objects.all()
    context =  {
        "areas" : areas
    }
    return render(regust,"area.html",context)

def create_area_blog(request):
    if request.method == "POST":
        form =CreateAreaBlog(request.POST)
        if form.is_valid():
            form.save()


            return redirect("http://127.0.0.1:8000/area/")
    else:
        area_form = CreateAreaBlog()

    context = {
        "area_form": area_form
    }
    return render(request, "create_area.html", context)


def delete_area(reguest,id):
    try:
        area =  AreaBlog.objects.get(pk=id)
        area.delete()
    except:
        return HttpResponse("не найден")
    return redirect("http://127.0.0.1:8000/area/")

def update_area(reguest,id):
    area = get_object_or_404(AreaBlog,pk=id)


    if reguest.method =='POST':
        form = UpdateAreaForm(reguest.POST,instance=area)
        if form.is_valid():
            form.save()
            return redirect("http://127.0.0.1:8000/area/")

    else:
            form =UpdateAreaForm(instance=area)



    context = {"update_form": form}
    return render (reguest, "update_form_blog.html",context)


def city_blog(regust):
    citys = CityBlog.objects.all()
    context =  {
        "citys" : citys
    }
    return render(regust,"city.html",context)

def create_city_blog(request):
    if request.method == "POST":
        form =CreateCityBlog(request.POST)
        if form.is_valid():
            form.save()


            return redirect("http://127.0.0.1:8000/city")
    else:
        city_form = CreateCityBlog()

    context = {
        "city_form": city_form
    }
    return render(request, "create_city.html", context)


def delete_city(reguest,id):
    try:
        city =  CityBlog.objects.get(pk=id)
        city.delete()
    except:
        return HttpResponse("не найден")
    return redirect("http://127.0.0.1:8000/city")



def update_city(reguest,id):
    city = get_object_or_404(CityBlog,pk=id)


    if reguest.method =='POST':
        form = UpdateCityForm(reguest.POST,instance=city)
        if form.is_valid():
            form.save()
            return redirect( "http://127.0.0.1:8000/city/")

    else:
            form =UpdateCityForm(instance=city)



    context = {"update_form": form}
    return render (reguest, "update_form_blog.html",context)

