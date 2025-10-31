from django.shortcuts import render, redirect, get_object_or_404
from .models import Blog,AreaBlog,CityBlog
from .forms import CreateBlog, UpdateBlogForm, CreateAreaBlog, UpdateAreaForm, CreateCityBlog, UpdateCityForm
from django.http import HttpResponse


def index(request):
    blogs = Blog.objects.all()
    context = {"blogs": blogs}
    return render(request, "index.html", context)


def create_blog(request):
    if request.method == "POST":
        form = CreateBlog(request.POST)
        if form.is_valid():
            form.save()
            return redirect("http://127.0.0.1:8000/")
    else:
        form = CreateBlog()
    return render(request, "main.html", {"form": form})


def update_blog(request, id):
    blog = get_object_or_404(Blog, pk=id)
    if request.method == 'POST':
        form = UpdateBlogForm(request.POST, instance=blog)
        if form.is_valid():
            form.save()
            return redirect("http://127.0.0.1:8000/")
    else:
        form = UpdateBlogForm(instance=blog)
    return render(request, "update_form_blog.html", {"update_form": form})


def delete_blog(request, id):
    try:
        blog = Blog.objects.get(pk=id)
        blog.delete()
    except:
        return HttpResponse("не найден")
    return redirect("http://127.0.0.1:8000/")


def about_info_blog(request):
    return render(request, "about.html")


def area_blog(request):
    areas = AreaBlog.objects.all()
    return render(request, "area.html", {"areas": areas})


def create_area_blog(request):
    if request.method == "POST":
        form = CreateAreaBlog(request.POST)
        if form.is_valid():
            form.save()
            return redirect("http://127.0.0.1:8000/area/")
    else:
        area_form = CreateAreaBlog()
    return render(request, "create_area.html", {"area_form": area_form})


def delete_area(request, id):
    try:
        area = AreaBlog.objects.get(pk=id)
        area.delete()
    except:
        return HttpResponse("не найден")
    return redirect("http://127.0.0.1:8000/area/")


def update_area(request, id):
    area = get_object_or_404(AreaBlog, pk=id)
    if request.method == 'POST':
        form = UpdateAreaForm(request.POST, instance=area)
        if form.is_valid():
            form.save()
            return redirect("http://127.0.0.1:8000/area/")
    else:
        form = UpdateAreaForm(instance=area)
    return render(request, "update_form_blog.html", {"update_form": form})


def city_blog(request):
    citys = CityBlog.objects.all()
    return render(request, "city.html", {"citys": citys})


def create_city_blog(request):
    if request.method == "POST":
        form = CreateCityBlog(request.POST)
        if form.is_valid():
            form.save()
            return redirect("http://127.0.0.1:8000/city/")
    else:
        city_form = CreateCityBlog()
    return render(request, "create_city.html", {"city_form": city_form})


def delete_city(request, id):
    try:
        city = CityBlog.objects.get(pk=id)
        city.delete()
    except:
        return HttpResponse("не найден")
    return redirect("http://127.0.0.1:8000/city/")


def update_city(request, id):
    city = get_object_or_404(CityBlog, pk=id)
    if request.method == 'POST':
        form = UpdateCityForm(request.POST, instance=city)
        if form.is_valid():
            form.save()
            return redirect("http://127.0.0.1:8000/city/")
    else:
        form = UpdateCityForm(instance=city)
    return render(request, "update_form_blog.html", {"update_form": form})
