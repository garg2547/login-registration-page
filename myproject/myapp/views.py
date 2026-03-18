from django.shortcuts import render,redirect

def home(request):
    if request.method == "POST":
        name = request.POST.get("fname")
        lastname = request.POST.get("lname")

        mydata = {
            "name" : name,
            "lastname" : lastname
        }
        return render(request,"result.html",mydata)

    return render(request, 'home.html')

users = {}

def register(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        users[username] = password

        return redirect("/login/")

    return render(request, "register.html")


def login(request):
    msg = ""

    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        if username in users and users[username] == password:
            return render(request, "result.html", {"msg":"Login Successful"})
        else:
            return render(request, "result.html", {"msg":"Invalid Username or Password"})

    return render(request, "login.html")
