from django.http import HttpResponse

def home1(request):
    return HttpResponse("""
        <h1>Homepage 1</h1>
        <p>This is the first page.</p>
    """)

def home2(request):
    return HttpResponse("""
        <h1>Homepage 2</h1>
        <p>This is the second page.</p>
    """)

def home3(request):
    return HttpResponse("""
        <h1>Homepage 3</h1>
        <p>This is the third page.</p>
    """)


def home(request, homePage):
    if homePage == "1":
        return home1(request)     # <-- returning the home1 view

    elif homePage == "2":
        return home2(request)     # <-- returning the home2 view

    elif homePage == "3":
        return home3(request)     # <-- returning the home3 view

    else:
        return HttpResponse("<h1>Invalid Page</h1>")