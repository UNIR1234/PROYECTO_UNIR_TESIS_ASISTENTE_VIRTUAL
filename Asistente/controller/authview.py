from django.shortcuts import render,redirect
from django.contrib import messages


def loginpage(request):
    if request.method =='POST':
        name=request.POST.get('username')
        passwd =request.POST.get('password') 
        if name=='alumno'and passwd=='123456':
             return redirect("/")
        else:
             if name=='docente'and passwd=='123456':
               return redirect("/docente")
             else:
                return redirect("/login") 
            

    return render(request ,"registration/login.html")


