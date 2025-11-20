from django.http import HttpResponse

def home1(request):
    return HttpResponse("""
        <h1>Homepage 1</h1>
        <p>This is the first page.</p>
        <a href='/home2/'>Go to Homepage 2</a>
    """)

def home2(request):
    return HttpResponse("""
        <h1>Homepage 2</h1>
        <p>This is the second page.</p>
        <a href='/home3/'>Go to Homepage 3</a>
    """)

def home3(request):
    return HttpResponse("""
        <h1>Homepage 3</h1>
        <p>This is the third page.</p>
        <a href='/home1/'>Go back to Homepage 1</a>
    """)

