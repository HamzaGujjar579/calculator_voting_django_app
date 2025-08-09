from django.shortcuts import render
from django.http import HttpResponse,JsonResponse
arr = ['php','python','java','javascript','laravel','R','flutter','html','coldfusion','D','matplob','perl','swift','Assembly language','Go','objective C']
globalcnt = dict()    

# Create your views here.
def index(request):
    mydict = {
        "arr" : arr
    }
    return render(request,'index.html',context = mydict)
def getquery(request):
    q = request.GET['Languages']
    if q in globalcnt:
        globalcnt[q] = globalcnt[q]+1
    else:
        globalcnt[q] = 1
    mydict = {
        "arr" : arr,
        "globalcnt" : globalcnt,
    }
    return render(request,'index.html',context = mydict)
def sortdata(request):
    global globalcnt
    globalcnt = dict(sorted(globalcnt.items(),key = lambda x : x[1] , reverse = True))
    mydict = {
        "arr" : arr,
        "globalcnt" : globalcnt,
    }
    return render(request,'index.html',context = mydict)
    