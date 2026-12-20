from django.shortcuts import render,redirect
from .models import University_Info

# Create your views here.

def GetCreatePage(request):
    return render(request , 'createuni.html')

def CreatePage(request):
    uid = request.GET['uid']
    uname = request.GET['uname']
    foundyear = request.GET['foundyear']
    email = request.GET['email']
    city = request.GET['city']
    mobile = request.GET['mobile']
    state = request.GET['state']
    web = request.GET['web']
    address = request.GET['address']

    University_Info.objects.create(
        uid = uid,
        uname = uname,
        foundation_year = foundyear,
        email = email,
        city = city,
        mobile = mobile,
        state = state,
        website = web,
        address = address,

    )
    return redirect('ShowUniversity')

def GetShowUniversity(request):
    unidb = University_Info.objects.all()
    return render(request, 'showuniversity.html')

def ShowUniversity(request):
    unidb = University_Info.objects.all()
    uid = request.GET.get('uid')
    if uid:
        unidb = University_Info.objects.filter(uid = uid)
    return render(request, 'showuniversity.html', {'unidb': unidb})

def GetSearchPage(request):
    return render(request, 'searchpage.html')

def SearchPage(request):
    unidb = University_Info.objects.all()
    uid = request.GET['uid']
    unidb = University_Info.objects.filter(uid__icontains = uid)
    return render(request, 'searchpage.html', {'unidb': unidb})

def GetUpdatePage(request):
    return render(request , 'updatepage.html')

def ShowUpdateData(request):
    uid = request.POST['uid']
    try:
        unidb = University_Info.objects.get(uid = uid)
    except ValueError:
        return render(request, 'updatepage.html',{'msg': 'Enter UID first'})
    except University_Info.DoesNotExist:
        return render(request, 'updatepage.html', {'msg': 'University Not Found'})
    except University_Info.MultipleObjectsReturned:
        unidb = University_Info.objects.get(uid = uid).first()
    return render(request, 'updatepage.html', {'unidb': unidb, 'msg': 'Enter UID first'})
    


def UpdatePagePage(request):
    if request.method == 'POST':
        uid = request.POST['uid']
        unidb = University_Info.objects.get(uid__icontains = uid)
        unidb.uid = request.POST['uid']
        unidb.uname = request.POST['uname']
        unidb.foundation_year = request.POST['foundyear']
        unidb.email = request.POST['email']
        unidb.city = request.POST['city']
        unidb.mobile = request.POST['mobile']
        unidb.state = request.POST['state']
        unidb.website = request.POST['web']
        unidb.address = request.POST['address']

        unidb.save()
        return redirect('ShowUniversity')


def DeletePage(request, uid):
    University_Info.objects.filter(uid = uid).delete()

    unidb = University_Info.objects.all()
    return render(request,'ShowUniversity.html', {'unidb':unidb})