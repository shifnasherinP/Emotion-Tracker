import abc
import smtplib
from datetime import datetime

from django.core.files.storage import FileSystemStorage
from django.http import HttpResponse, JsonResponse
from django.shortcuts import render, redirect

# Create your views here.
from myapp.models import *



def logout(request):
    request.session['lid']=''
    return redirect('/myapp/login/')


def login(request):
    return render(request,"loginindex.html")

def login_post(request):
    username=request.POST['textfield']
    password=request.POST['textfield2']
    LG1=Login.objects.filter(username=username,password=password)
    if LG1.exists():
        LG2=Login.objects.get(username=username,password=password)
        request.session['lid']=LG2.id
        if LG2.type=='admin':
            return HttpResponse("""<script>alert("login success");window.location='/myapp/adminhome/'</script>""")
        elif LG2.type=="psychiatrist":

            return HttpResponse("""<script>alert("Login success");window.location='/myapp/psyhome/'</script>""")
    else:
        return HttpResponse("""<script>alert("Invalid username or password");window.location='/myapp/login/'</script>""")

def adminhome(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request,"admin/index.html")


def addparent(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request,"admin/add_parent.html")

def addparent_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    student_name=request.POST['textfield']
    student_gender=request.POST['RadioGroup1']
    student_dob=request.POST['textfield3']
    student_email=request.POST['textfield4']
    phone=request.POST['textfield5']
    place=request.POST['textfield6']
    post=request.POST['textfield7']
    pin=request.POST['textfield8']
    district=request.POST['textfield9']
    state=request.POST['textfield10']
    parent_name=request.POST['textfield11']
    relation=request.POST['textfield12']
    job=request.POST['textfield13']
    student_photo=request.FILES['photo']






    L=Login()
    L.username=student_email
    import random
    new_password=random.randint(0000,9999)
    L.password=new_password
    L.type='parent'
    L.save()



    date=datetime.now().strftime('%Y%m%d-%H%M%S')+".jpg"
    FS=FileSystemStorage()
    FS.save(date,student_photo)
    path=FS.url(date)

    P=Parent()
    P.LOGIN=L
    P.studentname=student_name
    P.studentgender=student_gender
    P.dob=student_dob
    P.studentemail=student_email
    P.phone=phone
    P.place=place
    P.POST=post
    P.pin=pin
    P.district=district
    P.state=state
    P.parentname=parent_name
    P.relation=relation
    P.job=job
    P.studentphoto=path
    P.save()

    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.starttls()
    server.login("safedore3@gmail.com", "yqqlwlyqbfjtewam")  # App Password
    to = student_email
    subject = "Test Email"
    body = f"Dear {parent_name}, a parent has been successfully added to the emotion tracker.\n\nHere are your login details:\n\nUsername: {student_email}\nPassword: {str(new_password)}\n\nBest regards,\nTeam Emotion Tracker "

    # body = "Your new password is " + str(new_pass)
    msg = f"Subject: {subject}\n\n{body}"
    server.sendmail("safedore3@gmail.com", to, msg)
    # Disconnect from the server
    server.quit()
    return HttpResponse("""<script>alert("Added successfully");window.location='/myapp/viewparent/'</script>""")


def viewparent(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    res=Parent.objects.all()
    return render(request,"admin/view_parent.html",{'data':res})

def viewparent_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    search=request.POST['textfield']
    res = Parent.objects.filter(studentname__icontains=search)
    return render(request, "admin/view_parent.html", {'data': res})
def editparent(request,id):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    res=Parent.objects.get(id=id)
    return render(request,"admin/edit_parent.html",{"data":res})
def editparent_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    student_name = request.POST['textfield']
    student_gender = request.POST['RadioGroup1']
    student_dob = request.POST['textfield3']
    student_email = request.POST['textfield4']
    phone = request.POST['textfield5']
    place = request.POST['textfield6']
    post = request.POST['textfield7']
    pin = request.POST['textfield8']
    district = request.POST['textfield9']
    state = request.POST['textfield10']
    parent_name = request.POST['textfield11']
    relation = request.POST['textfield12']
    job = request.POST['textfield13']
    id=request.POST['id']



    pa=Parent.objects.get(id=id)
    if 'imagefield' in request.FILES:
        student_photo = request.FILES['imagefield']
        if student_photo !="":
            date = datetime.now().strftime('%Y%m%d-%H%M%S') + ".jpg"
            FS = FileSystemStorage()
            FS.save(date, student_photo)
            path = FS.url(date)
            pa.studentphoto = path

    pa.studentname=student_name
    pa.studentgender=student_gender
    pa.dob=student_dob
    pa.studentemail=student_email
    pa.phone=phone
    pa.place=place
    pa.POST=post
    pa.pin=pin
    pa.district=district
    pa.state=state
    pa.parentname=parent_name
    pa.relation=relation
    pa.job=job
    pa.save()
    return HttpResponse("""<script>alert("editparent success");window.location='/myapp/viewparent/'</script>""")

def deleteparent(request,id):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    Parent.objects.get(LOGIN_id=id).delete()
    Login.objects.get(id=id).delete()
    return HttpResponse("""<script>alert("Deleted successfully ");window.location='/myapp/viewparent/'</script>""")



def addpsychiatrist(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request,"admin/add_psychiatrist.html")
def addpsychiatrist_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    Name=request.POST['textfield']
    Email=request.POST['textfield2']
    Phone=request.POST['textfield3']
    gender=request.POST['RadioGroup1']
    Place=request.POST['textfield4']
    Post=request.POST['textfield5']
    Pin=request.POST['textfield5']
    District=request.POST['textfield7']
    State=request.POST['textfield8']
    proof=request.FILES['imageField']
    photo=request.FILES['imageField2']
    Qualification=request.POST['textfield9']

    L = Login()
    L.username =Email
    import random
    new_password = random.randint(0000, 9999)
    L.password = new_password
    L.type = 'psychiatrist'
    L.save()

    date = datetime.now().strftime('%Y%m%d-%H%M%S') + ".jpg"
    FS = FileSystemStorage()
    FS.save(date,photo)
    path = FS.url(date)

    date = datetime.now().strftime('%Y%m%d-%H%M%S') + ".pdf"
    FS = FileSystemStorage()
    FS.save(date, proof)
    path1 = FS.url(date)

    p=Psychiatrist()
    p.LOGIN=L
    p.name=Name
    p.email=Email
    p.phone=Phone
    p.gender=gender
    p.place=Place
    p.post=Post
    p.pin=Pin
    p.district=District
    p.state=State
    p.proof=path1
    p.photo=path
    p.qualification=Qualification
    p.save()

    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.starttls()
    server.login("emotiontracker3@gmail.com", "kqvk yank gvza qfnj")  # App Password
    to = Email
    subject = "Test Email"
    body = f"Dear {Name}, a psychiatrist has been successfully added to the emotion tracker.\n\nHere are your login details:\n\nUsername: {Email}\nPassword: {str(new_password)}\n\nBest regards,\nTeam Emotion Tracker"

    # body = "Your new password is " + str(new_pass)
    msg = f"Subject: {subject}\n\n{body}"
    server.sendmail("emotiontracker3@gmail.com", to, msg)
    # Disconnect from the server
    server.quit()

    return HttpResponse("""<script>alert(" Added successfully");window.location='/myapp/viewpsychiatrist/'</script>""")


def viewpsychiatrist(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    abc=Psychiatrist.objects.all()
    return render(request, "admin/view_psychiatrist.html",{'data':abc})
def viewpsychiatrist_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    search=request.POST['textfield']
    abc = Psychiatrist.objects.filter(name__icontains=search)
    return render(request, "admin/view_psychiatrist.html", {'data': abc})
def editpsychiatrist(request,id):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    abc=Psychiatrist.objects.get(id=id)
    return render(request, "admin/edit_psychiatrist.html",{"data":abc})
def editpsychiatrist_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    Name = request.POST['textfield']
    Email = request.POST['textfield2']
    Phone = request.POST['textfield3']
    gender = request.POST['RadioGroup1']
    Place = request.POST['textfield4']
    Post = request.POST['textfield5']
    Pin = request.POST['textfield5']
    District = request.POST['textfield7']
    State = request.POST['textfield8']
    Qualification = request.POST['textfield9']
    id=request.POST['id']

    psy=Psychiatrist.objects.get(id=id)
    if 'imagefield2' in request.FILES:
        photo = request.FILES['imagefield2']
        if photo !="":
            date = datetime.now().strftime('%Y%m%d-%H%M%S') + "-1.jpg"
            FS = FileSystemStorage()
            FS.save(date, photo)
            path = FS.url(date)
            psy.photo = path
    if 'imageField' in request.FILES:
        proof = request.FILES['imageField']
        if proof !="":
            date1 = datetime.now().strftime('%Y%m%d-%H%M%S') + ".jpg"
            FS1 = FileSystemStorage()
            FS.save(date1, proof)
            path2 = FS1.url(date)
            psy.proof = path2

    psy.name=Name
    psy.email=Email
    psy.phone=Phone
    psy.gender=gender
    psy.place=Place
    psy.post=Post
    psy.pin=Pin
    psy.district=District
    psy.state=State
    psy.qualification=Qualification
    psy.save()

    return HttpResponse("""<script>alert("editpsychiatrist success");;window.location='/myapp/viewpsychiatrist/'</script>""")

def deletepsychiatrist(request,id):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    Psychiatrist.objects.get(LOGIN_id=id).delete()
    Login.objects.get(id=id).delete()
    return HttpResponse("""<script>alert("Deleted successfully");window.location='/myapp/viewpsychiatrist/'</script>""")


def addemotion(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request, "admin/add_emotion.html")
def addemotion_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    date=request.POST['textfield2']
    emotion=request.POST['textfield']
    return HttpResponse("""<script>alert("addemotion success");window.location='/myapp/viewemotion/'</script>""")

def viewemotion(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    zxc=Emotion.objects.all()
    return render(request, "admin/view_emotion.html",{'data':zxc})
def viewemotion_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    from_date=request.POST['fromdate']
    todate=request.POST['todate']
    zxc = Emotion.objects.filter(date__range=[from_date,todate])
    return render(request, "admin/view_emotion.html", {'data': zxc})
def editemotion(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request, "admin/edit_emotion.html")
def editemotion_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    date = request.POST['textfield2']
    emotion = request.POST['textfield']
    return HttpResponse("""<script>alert("Edited  successfully");window.location'/myapp/viewemotion/'</script>""")


def addnotification(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request, "admin/add_notification.html")
def addnotification_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    date=request.POST['textfield']
    Description=request.POST['textfield2']
    title=request.POST['textfield3']

    n=Notification()
    n.date=date
    n.discription=Description
    n.title=title
    n.save()

    return HttpResponse("""<script>alert("Added successfully");window.location='/myapp/viewnotification/'</script>""")

def viewnotification(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    qwe=Notification.objects.all()
    return render(request, "admin/view_notification.html",{'data':qwe})
def viewnotification_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    from_date=request.POST['fromdate']
    todate=request.POST['todate']
    qwe = Notification.objects.filter(date__range=[from_date,todate])
    return render(request, "admin/view_notification.html", {'data': qwe})
def editnotification(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request, "admin/edit_notification.html")
def editnotification_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    date = request.POST['textfield']
    Description = request.POST['textfield2']
    title = request.POST['textfield3']
    return HttpResponse("""<script>alert("Edited successfully");window.location='/myapp/viewnotification/'</script>""")

def deletenotification(request,id):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    Notification.objects.get(id=id).delete()
    return HttpResponse("""<script>alert("Deleted successfully");window.location='/myapp/viewnotification/'</script>""")

def addstaff(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request, "admin/add_staff.html")
def addstaff_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    name=request.POST['textfield']
    gender=request.POST['RadioGroup1']
    DOB=request.POST['textfield3']
    Email=request.POST['textfield4']
    phone=request.POST['textfield5']
    photo=request.FILES['imageField']
    qualification=request.POST['textfield6']
    proof=request.FILES['imageField2']
    place=request.POST['textfield2']
    post=request.POST['textfield7']
    pin=request.POST['textfield8']
    district=request.POST['textfield9']
    state=request.POST['textfield10']

    L = Login()
    L.username = Email
    import random
    new_password = random.randint(0000, 9999)
    L.password = new_password
    L.type = 'staff'
    L.save()

    date = datetime.now().strftime('%Y%m%d-%H%M%S') + ".jpg"
    FS = FileSystemStorage()
    FS.save(date, photo)
    path = FS.url(date)

    date = datetime.now().strftime('%Y%m%d-%H%M%S') + ".pdf"
    FS = FileSystemStorage()
    FS.save(date, proof)
    path1 = FS.url(date)

    s=Staff()
    s.LOGIN=L
    s.name=name
    s.gender=gender
    s.dob=DOB
    s.email=Email
    s.phone=phone
    s.photo=path
    s.qualification=qualification
    s.proof=path1
    s.place=place
    s.post=post
    s.pin=pin
    s.distric=district
    s.state=state
    s.save()

    server = smtplib.SMTP('smtp.gmail.com', 587)
    server.starttls()
    server.login("emotiontracker3@gmail.com", "kqvk yank gvza qfnj")  # App Password
    to = Email
    subject = "Test Email"
    body = f"Dear {name}, a psychiatrist has been successfully added to the emotion tracker.\n\nHere are your login details:\n\nUsername: {Email}\nPassword: {str(new_password)}\n\nBest regards,\nTeam Emotion Tracker"

    # body = "Your new password is " + str(new_pass)
    msg = f"Subject: {subject}\n\n{body}"
    server.sendmail("emotiontracker3@gmail.com", to, msg)
    # Disconnect from the server
    server.quit()

    return HttpResponse("""<script>alert("Added successfully");window.location='/myapp/viewstaff/'</script>""")
def viewstaff(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    mnb=Staff.objects.all()
    return render(request, "admin/view_staff.html",{'data':mnb})
def viewstaff_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    search=request.POST['textfield']
    mnb = Staff.objects.filter(name__icontains=search)
    return render(request, "admin/view_staff.html", {'data': mnb})
def editstaff(request,id):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    mnb=Staff.objects.get(id=id)
    return render(request, "admin/edit_staff.html",{"data":mnb})

def edit_staff_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    n=request.POST['textfield']
    g=request.POST['gender']
    d=request.POST['textfield3']
    e=request.POST['textfield4']
    ph=request.POST['textfield5']
    q=request.POST['textfield6']
    pl=request.POST['textfield2']
    po=request.POST['textfield7']
    pi=request.POST['textfield8']
    dis=request.POST['textfield9']
    st=request.POST['textfield10']
    print(st,"sdbbdhs")
    id=request.POST['id']
    sf=Staff.objects.get(id=id)

    if 'imagefield'in request.FILES:
        pt = request.FILES['imagefield']
        if pt !="":
            date = datetime.now().strftime('%Y%m%d-%H%M%S') + ".jpg"
            FS = FileSystemStorage()
            FS.save(date, pt)
            path = FS.url(date)
            sf.photo = path
    if 'imageField2' in request.FILES:
        pr= request.FILES['imageField2']
        if pr !="":
            date = datetime.now().strftime('%Y%m%d-%H%M%S') + ".jpg"
            FS = FileSystemStorage()
            FS.save(date, pr)
            path1 = FS.url(date)
            sf.proof = path1

    sf.name = n
    sf.gender=g
    sf.dob=d
    sf.email=e
    sf.phone=ph
    sf.qualification=q
    sf.place=pl
    sf.post=po
    sf.pin=pi
    sf.distric=dis
    sf.state=st
    sf.save()


    return HttpResponse('''<script>alert("Edited...");window.location='/myapp/viewstaff/'</script>''')


# def editstaff_post(request):
#     name = request.POST['textfield']
#     gender = request.POST['gender']
#     DOB = request.POST['textfield3']
#     Email = request.POST['textfield4']
#     phone = request.POST['textfield5']
#     qualification = request.POST['textfield6']
#     place = request.POST['textfield2']
#     post = request.POST['textfield7']
#     pin = request.POST['textfield8']
#     district = request.POST['textfield9']
#     state = request.POST['textfield10']
#     id=request.POST=['id']
#
#     st=Staff.objects.get(id=id)
#     if 'imageField' in request.FILES:
#         photo = request.FILES['imageField']
#         if photo !="":
#             date = datetime.now().strftime('%Y%m%d-%H%M%S') + ".jpg"
#             FS = FileSystemStorage()
#             FS.save(date,photo )
#             path = FS.url(date)
#             st.photo = path
#
#
#     if 'imageField2' in request.FILES:
#         proof = request.FILES['imageField2']
#         if proof !="":
#             date = datetime.now().strftime('%Y%m%d-%H%M%S') + ".jpg"
#             FS = FileSystemStorage()
#             FS.save(date,proof )
#             path1 = FS.url(date)
#             st.proof = path1
#     st.name=name
#     st.gender=gender
#     st.dob=DOB
#     st.email=Email
#     st.phone=phone
#     st.qualification=qualification
#     st.place=place
#     st.post=post
#     st.pin=pin
#     st.distric=district
#     st.state=state
#     st.save()
#
#     return HttpResponse("""<script>alert("Edited sucessfully");window.location='/myapp/viewstaff/'</script>""")
def deletestaff(request,id):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    Staff.objects.get(LOGIN_id=id).delete()
    Login.objects.get(id=id).delete()
    return HttpResponse("""<script>alert("Deleted successfully");window.location='/myapp/viewstaff/'</script>""")


def addfeedback(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request, "admin/add_feedback.html")
def addfeedback_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    date=request.POST['textfield']
    feedback=request.POST['textfield2']
    return HttpResponse("""<script>alert("addfeedback success")</script>""")
def viewfeedback(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    zxc=feedback.objects.all()
    return render(request, "admin/view_feedback.html",{'data':zxc})
def viewfeedback_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    from_date=request.POST['fromdate']
    todate=request.POST['todate']
    zxc = feedback.objects.filter(date__range=[from_date,todate])
    return render(request, "admin/view_feedback.html", {'data': zxc})
def editfeedback(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request, "admin/edit_feedback.html")
def editfeedback_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    date = request.POST['textfield']
    feedback = request.POST['textfield2']
    return HttpResponse("""<script>alert("Edited successfully")</script>""")


def addcomplaint(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request, "admin/add_complaint.html")
def addcomplaint_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    date=request.POST['textfield']
    complaint=request.POST['textfield2']
    status=request.POST['textfield3']
    return HttpResponse("""<script>alert("Added  successfully")</script>""")
def viewcomplaint(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    asd=Complaint.objects.all()
    return render(request, "admin/view_complaint.html",{'data':asd})
def viewcomplaint_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    from_date = request.POST['fromdate']
    todate = request.POST['todate']
    asd = Complaint.objects.filter(date__range=[from_date,todate])
    return render(request, "admin/view_complaint.html", {'data': asd})
def editcomplaint(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request, "admin/edit_complaint.html")
def editcomplaint_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    date = request.POST['textfield']
    complaint = request.POST['textfield2']
    status = request.POST['textfield3']
    return HttpResponse("""<script>alert("Edited successfully")</script>""")


def sendreply(request,id):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request, "admin/send_reply.html",{"id":id})
def sendreply_post(request,id):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    reply=request.POST['textfield']
    Complaint.objects.filter(id=id).update(replay=reply,status="replied")
    return HttpResponse("""<script>alert("sendreply success");window.location='/myapp/viewcomplaint'</script>""")


def changepassword(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request, "admin/change_password.html")
def changepassword_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    old_password=request.POST['textfield']
    new_password=request.POST['textfield2']
    confirm_password=request.POST['textfield3']
    lg1=Login.objects.filter(id=request.session['lid'],password=old_password)
    if lg1.exists():
        if new_password==confirm_password:
            lg2=Login.objects.filter(id=request.session['lid'], password=old_password).update(password=new_password)
            return HttpResponse("""<script>alert("Password changed");window.location='/myapp/login/'</script>""")
        else:
            return HttpResponse("""<script>alert("Password does not match");window.location='/myapp/changepassword/'</script>""")
    else:
        return HttpResponse("""<script>alert("Invalid password");window.location='/myapp/changepassword/'</script>""")



def psychhome(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request,"psychiatrist/index.html")


def viewprofile(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    abc=Psychiatrist.objects.get(LOGIN_id=request.session['lid'])
    return render(request, "psychiatrist/view_profile.html",{'data':abc})

def editviewprofile(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    abc = Psychiatrist.objects.get(LOGIN_id=request.session['lid'])
    return render(request, "psychiatrist/edit_view_profile.html",{'data':abc})

def editviewprofile_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    Name=request.POST['textfield']
    Email=request.POST['textfield2']
    Phone=request.POST['textfield3']
    Gender=request.POST['RadioGroup1']
    Place=request.POST['textfield5']
    Post=request.POST['textfield6']
    Pin=request.POST['textfield7']
    District=request.POST['textfield8']
    State=request.POST['textfield9']
    Qualification=request.POST['textfield12']
    id=request.POST['id']

    pro=Psychiatrist.objects.get(id=id)

    if 'imageField2' in request.FILES:
        Photo = request.FILES['imageField2']
        if Photo != "":
            date = datetime.now().strftime('%Y%m%d-%H%M%S') + ".jpg"
            FS = FileSystemStorage()
            FS.save(date, Photo)
            path = FS.url(date)
            pro.photo = path
    if 'imageField' in request.FILES:
        Proof = request.FILES['imageField']
        if Proof != "":
            date = datetime.now().strftime('%Y%m%d-%H%M%S') + ".jpg"
            FS = FileSystemStorage()
            FS.save(date, Proof)
            path2 = FS.url(date)
            pro.proof = path2
    pro.name=Name
    pro.email=Email
    pro.phone=Phone
    pro.gender=Gender
    pro.place=Place
    pro.post=Post
    pro.pin=Pin
    pro.district=District
    pro.state=State
    pro.qualification=Qualification
    pro.save()
    return HttpResponse("""<script>alert("Edited successfully");window.location='/myapp/viewprofile/#book'</script>""")
def addchat(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request, "psychiatrist/add_chat.html")
def addchat_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    message=request.POST['textfield']
    date=request.POST['textfield2']
    return HttpResponse("""<script>alert("addchat success")</script>""")
def viewchat(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request, "psychiatrist/view_chat.html")
def viewchat_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    from_date=request.POST['fromdate']
    todate=request.POST['todate']
    return render(request, "psychiatrist/view_chat.html")
def editchat(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request, "psychiatrist/edit_chat.html")
def editchat_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    message = request.POST['textfield']
    date = request.POST['textfield2']
    return HttpResponse("""<script>alert("editchat success")</script>""")


def addschedule(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request,"psychiatrist/add_schedule.html")


def addschedule_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    date=request.POST['textfield3']
    from_time=request.POST['textfield2']
    to_time=request.POST['textfield']

    s=Schedule()
    s.date=date
    s.from_time=from_time
    s.to_time=to_time
    s.PSYCHIATRIST_id=Psychiatrist.objects.get(LOGIN_id=request.session['lid']).id
    s.save()


    return HttpResponse("""<script>alert('Added successfully');window.location='/myapp/viewschedule/#book'</script>""")

def viewschedule(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    zxc=Schedule.objects.filter(PSYCHIATRIST__LOGIN_id= request.session['lid'])
    return render(request, "psychiatrist/view_schedule.html",{'data':zxc})

def viewschedule_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    from_date=request.POST['fromdate']
    todate=request.POST['todate']
    zxc = Schedule.objects.filter(PSYCHIATRIST__LOGIN_id=request.session['lid'],date__range=[from_date,todate])
    return render(request, "psychiatrist/view_schedule.html", {'data': zxc})


def editschedule(request,id):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    data=Schedule.objects.get(id=id)
    return render(request,"psychiatrist/edit_schedule.html",{'data':data})

def editschedule_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    date = request.POST['textfield3']
    from_time = request.POST['textfield2']
    to_time = request.POST['textfield']
    sd=request.POST['id']
    data=Schedule.objects.get(id=sd)
    data.date=date
    data.from_time=from_time
    data.to_time=to_time
    data.save()
    return HttpResponse("""<script>alert("Edited successfully");window.location='/myapp/viewschedule/#book'</script>""")
def deleteshedule(request,id):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    Schedule.objects.filter(id=id).delete()
    return HttpResponse("""<script>alert("Deleted successfully");window.location='/myapp/viewschedule/#book'</script>""")


def addappoinment(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request, "psychiatrist/add_appoinment.html")
def addappoinment_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    date=request.POST['textfield']
    status=request.POST['textfield4']
    return HttpResponse("""<script>alert("addappoinment success");window.location='/myapp/viewappoinment/#book'</script>""")
def viewappoinment(request,sid):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    request.session['sid']=sid
    print(request.session['sid'],"hsjdhsdshdgs")
    a=Appointment.objects.filter(SCHEDULE_id=sid)
    return render(request, "psychiatrist/view_appoinment.html",{'data':a})

def viewappoinment_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    from_date=request.POST['fromdate']
    todate=request.POST['todate']
    a = Appointment.objects.filter(SCHEDULE_id=request.session['sid'],date__range=[from_date,todate])
    return render(request, "psychiatrist/view_appoinment.html", {'data': a})

def uploadreport(request,id):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request,"psychiatrist/uploadreport.html",{'id':id})

def uploadreport_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    File=request.FILES['textfield']
    id=request.POST['id']

    date = datetime.now().strftime('%Y%m%d-%H%M%S') + ".pdf"
    FS = FileSystemStorage()
    FS.save(date, File)
    path = FS.url(date)

    Appointment.objects.filter(id=id).update(report=path)

    return HttpResponse('''<script>alert("uploaded");window.location='/myapp/viewappoinment/{id}'</script>''')

def editappoinment(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request, "psychiatrist/view_appoinment.html")
def editappoinment_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    date = request.POST['textfield']
    status = request.POST['textfield4']
    return HttpResponse("""<script>alert("editappoinment success")</script>""")

def psyaddemotion(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request, "psychiatrist/add_emotion.html")
def psyaddemotion_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    date=request.POST['textfield2']
    emotion=request.POST['button']
    return HttpResponse("""<script>alert("addemotion success")</script>""")
def psyviewemotion(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    asd=Emotion.objects.all()
    return render(request, "psychiatrist/view_emotion.html",{'data':asd})



def psyviewemotion_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    search=request.POST['search']
    asd = Emotion.objects.filter(PARENT__studentname__icontains=search)
    return render(request, "psychiatrist/view_emotion.html", {'data': asd})
def psyeditemotion(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request, "psychiatrist/edit_emotion.html")
def psyeditemotion_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    date = request.POST['textfield2']
    emotion = request.POST['button']
    return HttpResponse("""<script>alert("editemotion success")</script>""")



def psyAppoinment_emotionviewemotion(request,id):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    asd=Emotion.objects.filter(PARENT_id=id)
    happy=Emotion.objects.filter(PARENT_id=id,emotion="Happy").count()
    sad=Emotion.objects.filter(PARENT_id=id,emotion="Sad").count()
    angry=Emotion.objects.filter(PARENT_id=id,emotion="Angry").count()
    surprised=Emotion.objects.filter(PARENT_id=id,emotion="Surprised").count()
    fearfull=Emotion.objects.filter(PARENT_id=id,emotion="Fearful").count()
    neutral=Emotion.objects.filter(PARENT_id=id,emotion="Neutral").count()
    print(happy)


    print(asd,"sdfghjkl;'")


    return render(request, "psychiatrist/studentemotion.html",{'data':asd,'happy':happy,'sad':sad,'angry':angry,'surprised':surprised,'fearfull':fearfull,'neutral':neutral})






def psychangepassword(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request, "psychiatrist/change_password.html")
def psychangepassword_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    old_password=request.POST['textfield']
    new_password=request.POST['textfield2']
    confirm_password=request.POST['textfield3']
    lg1=Login.objects.filter(id=request.session['lid'],password=old_password)
    if lg1.exists():
        if new_password==confirm_password:
            lg2=Login.objects.filter(id=request.session['lid'],password=old_password).update(password=new_password)
            return HttpResponse("""<script>alert("Password changed");window.location='/myapp/login/'</script>""")
        else:
            return HttpResponse("""<script>alert("Password does not match");window.location='/myapp/psychangepassword/'</script>""")
    else:
        return HttpResponse("""<script>alert("Invalid Password");window.location='/myapp/psychangepassword/'</script>""")


def psyhome(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request, "psychiatrist/index.html")



#======================chat==============

def psychiatrist_chat(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    re=Parent.objects.all()
    return render(request,'psychiatrist/chat.html',{'data':re})


def psychiatristviewchat(request,id):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    fromid =request.session['lid']
    toid = id
    print(id)
    if Parent.objects.filter(LOGIN_id=toid).exists():
        user=Parent.objects.get(LOGIN_id=toid)
        u=[]
        u.append(user)
        # lmid = request.POST["lastmsgid"]
        from django.db.models import Q

        res = chat.objects.filter(Q(FROM_id=fromid, TO_id=toid) | Q(FROM_id=toid, TO_id=fromid))
        l = []

        for i in res:
            l.append({"id": i.id, "msg": i.message, "from_id": i.FROM_id, "date": i.date, "to": i.TO_id})

        return JsonResponse({'data':l,'name':user.studentname,'photo':user.studentphoto})
    else:
        return JsonResponse({'data':""})


def psychiatrist_sendchat(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    FROM_id=request.session['lid']
    msg=request.GET.get('msg')
    senid=request.GET.get('senid')
    TO_id=senid
    # print(FROM_id)
    # print(TOID_id)


    from  datetime import datetime
    c=chat()
    c.FROM_id=FROM_id
    c.TO_id=TO_id
    c.message=msg
    c.date=datetime.now()
    c.save()
    return JsonResponse({'status':"ok"})




#=========================================





def parentaddemotion(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request, "parent/add_emotion.html")
def parentaddemotion_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    date=request.POST['textfield2']
    emotion=request.POST['button']
    return HttpResponse("""<script>alert("addemotion success")</script>""")
def parentviewemotion(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request, "parent/view_emotion.html")
def parentviewemotion_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    from_date=request.POST['fromdate']
    todate=request.POST['todate']
    return render(request, "parent/view_emotion.html")
def parenteditemotion(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request, "parent/edit_emotion.html")
def parenteditemotion_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    date = request.POST['textfield2']
    emotion = request.POST['button']
    return HttpResponse("""<script>alert("editemotion success")</script>""")


def parentaddchat(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request, "parent/add_chat.html")
def parentaddchat_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    message=request.POST['textfield']
    date=request.POST['textfield2']
    return HttpResponse("""<script>alert("addchat success")</script>""")
def parentviewchat(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request, "parent/view_chat.html")
def parentviewchat_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    from_date=request.POST['fromdate']
    todate=request.POST['todate']
    return render(request, "parent/view_chat.html")
def parenteditchat(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request, "parent/edit_chat.html")
def parenteditchat_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    message = request.POST['textfield']
    date = request.POST['textfield2']
    return HttpResponse("""<script>alert("editchat success")</script>""")


def parentaddpsychiatrist(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request,"parent/add_psychiatrist.html")
def parentaddpsychiatrist_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    Name=request.POST['textfield']
    Email=request.POST['textfield2']
    Phone=request.POST['textfiel3']
    gender=request.POST['RadioGroup1']
    Place=request.POST['textfield4']
    Post=request.POST['textfield5']
    Pin=request.POST['textfield5']
    District=request.POST['textfield7']
    State=request.POST['textfield8']
    proof=request.POST['imageField']
    photo=request.POST['imageField2']
    Qualification=request.POST['textfield9']
    return HttpResponse("""<script>alert("addpsychiatrist success")</script>""")

def parentviewpsychiatrist(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request, "parent/view_psychiatrist.html")
def parentviewpsychiatrist_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    search=request.POST['textfield']
    return render(request, "parent/view_psychiatrist.html")
def parenteditpsychiatrist(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request, "parent/edit_psychiatrist.html")
def parenteditpsychiatrist_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    Name = request.POST['textfield']
    Email = request.POST['textfield2']
    Phone = request.POST['textfiel3']
    gender = request.POST['RadioGroup1']
    Place = request.POST['textfield4']
    Post = request.POST['textfield5']
    Pin = request.POST['textfield5']
    District = request.POST['textfield7']
    State = request.POST['textfield8']
    proof = request.POST['imageField']
    photo = request.POST['imageField2']
    Qualification = request.POST['textfield9']
    return HttpResponse("""<script>alert("editpsychiatrist success")</script>""")


def parentaddschedule(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request, "parent/add_schedule.html")
def parentaddschedule_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    date=request.POST['textfield3']
    from_time=request.POST['textfield2']
    to_time=request.POST['textfield']
    return HttpResponse("""<script>alert("addschedule success")</script>""")
def parentviewschedule(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request, "parent/view_schedule.html")
def parentviewschedule_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    from_date=request.POST['fromdate']
    todate=request.POST['todate']
    return render(request, "parent/view_schedule.html")
def parenteditschedule(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request, "parent/edit_schedule.html")
def parenteditschedule_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    date = request.POST['textfield3']
    from_time = request.POST['textfield2']
    to_time = request.POST['textfield']
    return HttpResponse("""<script>alert("editschedule success")</script>""")


def parentaddappoinment(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request, "parent/add_appoinment.html")
def parentaddappoinment_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    date=request.POST['textfield']
    status=request.POST['textfield4']
    return HttpResponse("""<script>alert("addappoinment success")</script>""")
def parentviewappoinment(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request, "parent/view_appoinment.html")
def parentviewappoinment_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    from_date=request.POST['fromdate']
    todate=request.POST['todate']
    return render(request, "parent/view_appoinment.html")





def parenteditappoinment(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request, "parent/view_appoinment.html")
def parenteditappoinment_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    date = request.POST['textfield']
    status = request.POST['textfield4']
    return HttpResponse("""<script>alert("editappoinment success")</script>""")


def parentaddfeedback(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request, "parent/add_feedback.html")
def parentaddfeedback_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    date=request.POST['textfield']
    feedback=request.POST['textfield2']
    return HttpResponse("""<script>alert("addfeedback success")</script>""")
def parentviewfeedback(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request, "parent/view_feedback.html")
def parentviewfeedback_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    from_date=request.POST['fromdate']
    todate=request.POST['todate']
    return render(request, "parent/view_feedback.html")
def parenteditfeedback(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request, "parent/edit_feedback.html")
def parenteditfeedback_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    date = request.POST['textfield']
    feedback = request.POST['textfield2']
    return HttpResponse("""<script>alert("editfeedback success")</script>""")


def parentaddcomplaint(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request, "parent/add_complaint.html")
def parentaddcomplaint_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    date=request.POST['textfield']
    complaint=request.POST['textfield2']
    status=request.POST['textfield3']
    return HttpResponse("""<script>alert("addcomplaint success")</script>""")
def parentviewcomplaint(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request, "parent/view_complaint.html")
def parentviewcomplaint_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    from_date = request.POST['fromdate']
    todate = request.POST['todate']
    return render(request, "parent/view_complaint.html")
def parenteditcomplaint(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request, "parent/edit_complaint.html")
def parenteditcomplaint_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    date = request.POST['textfield']
    complaint = request.POST['textfield2']
    status = request.POST['textfield3']
    return HttpResponse("""<script>alert("editcomplaint success")</script>""")

def viewreply(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request, "parent/view_reply.html")
def viewreply_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    search = request.POST['textfield']
    return render(request, "parent/view_reply.html")

def parent_changepassword(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request, "parent/change_password.html")
def parent_changepassword_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    old_password=request.POST['textfield']
    new_password=request.POST['textfield2']
    confirm_password=request.POST['textfield3']
    return HttpResponse("""<script>alert("changepassword success")</script>""")

def viewprofilestaff(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request, "staff/viewprofile_staff.html")

def editviewprofilestaff(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request, "staff/edit_viewprofile_staff.html")
def editviewprofilestaff_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    name = request.POST['textfield']
    gender = request.POST['RadioGroup1']
    DOB = request.POST['textfield3']
    Email = request.POST['textfield4']
    phone = request.POST['textfield5']
    photo = request.POST['imageField']
    qualification = request.POST['textfield6']
    proof = request.POST['imageField2']
    place = request.POST['textfield2']
    post = request.POST['textfield7']
    pin = request.POST['textfield8']
    district = request.POST['textfield9']
    state = request.POST['textfield10']

    return HttpResponse("""<script>alert("editviewprofilestaff success")</script>""")


def staffaddnotification(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request, "staff/add_notification.html")
def staffaddnotification_post(request):
    date=request.POST['textfield']
    Description=request.POST['textfield2']
    title=request.POST['textfield3']
    return HttpResponse("""<script>alert("addnotification success")</script>""")

# def staffviewnotification(request):
#     return render(request, "staff/view_notification.html")
# def staffviewnotification_post(request):
#     from_date=request.POST['fromdate']
#     todate=request.POST['todate']
#     return render(request, "staff/view_notification.html")

def staffeditnotification(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request, "staff/edit_notification.html")
def staffeditnotification_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    date = request.POST['textfield']
    Description = request.POST['textfield2']
    title = request.POST['textfield3']
    return HttpResponse("""<script>alert("editnotification success")</script>""")


def staffaddchat(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request, "staff/add_chat.html")
def staffaddchat_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    message=request.POST['textfield']
    date=request.POST['textfield2']
    return HttpResponse("""<script>alert("addchat success")</script>""")
def staffviewchat(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request, "staff/view_chat.html")
def staffviewchat_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    from_date=request.POST['fromdate']
    todate=request.POST['todate']
    return render(request, "staff/view_chat.html")
def staffeditchat(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request, "staff/edit_chat.html")
def staffeditchat_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    message = request.POST['textfield']
    date = request.POST['textfield2']
    return HttpResponse("""<script>alert("editchat success")</script>""")


def staffaddemotion(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request, "staff/add_emotion.html")
def staffaddemotion_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    date=request.POST['textfield2']
    emotion=request.POST['button']
    return HttpResponse("""<script>alert("addemotion success")</script>""")
def staffviewemotion(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request, "staff/view_emotion.html")
def staffviewemotion_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    from_date=request.POST['fromdate']
    todate=request.POST['todate']
    return render(request, "staff/view_emotion.html")
def staffeditemotion(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request, "staff/edit_emotion.html")
def staffeditemotion_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    date = request.POST['textfield2']
    emotion = request.POST['button']
    return HttpResponse("""<script>alert("editemotion success")</script>""")


def staff_changepassword(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    return render(request, "staff/change_password.html")
def staff_changepassword_post(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    old_password=request.POST['textfield']
    new_password=request.POST['textfield2']
    confirm_password=request.POST['textfield3']
    return HttpResponse("""<script>alert("changepassword success")</script>""")









def parentlogin(request):

    Username=request.POST['Username']
    Password=request.POST['Password']
    print(Username)
    LG1 = Login.objects.filter(username=Username, password=Password)
    if LG1.exists():
        LG2 = Login.objects.get(username=Username, password=Password)
        if LG2.type == 'parent':
            return JsonResponse({'status': 'ok','lid':LG2.id,'type':LG2.type})
        elif LG2.type=='staff':
            print(LG2.type)
            return JsonResponse({'status': 'ok','lid':LG2.id,'type':LG2.type})
        else:
            return JsonResponse({'status': 'no'})
    else:
        return JsonResponse({'status': 'no'})


def parentchangepswdnew(request):

    lid=request.POST['lid']
    old_password = request.POST['oldpassword']
    new_password = request.POST['newpassword']
    confirm_password = request.POST['confirmpassword']
    lg1 = Login.objects.filter(id=lid, password=old_password)
    if lg1.exists():
        Login.objects.get(id=lid, password=old_password)
        if new_password == confirm_password:
            lg2 = Login.objects.filter(id=lid).update(password=confirm_password)
            return JsonResponse({'status': 'ok'})
        else:
            return JsonResponse({'status': 'no'})
    else:
        return JsonResponse({'status': 'no'})

def parentviewemotion(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    lid=request.POST['lid']
    abc = Emotion.objects.filter(PARENT__LOGIN_id=lid)

    l = []
    for i in abc:
        l.append({
            'id':i.id,
            'date':i.date,
            'emotions':i.emotion
        })

    print(l,"===",lid)

    return JsonResponse({'status': 'ok','data':l})

def parentviewpsychiatrist(request):
    if request.session['lid']=='':
        return HttpResponse("""<script>alert("Please Login");window.location='/myapp/login/'</script>""")

    abc=Psychiatrist.objects.all()
    l=[]
    for i in abc:
        l.append({
            'id':i.id,
            'LOGIN':i.LOGIN.id,
            'name':i.name,
            'Email':i.Email,
            'phone':i.phone,
            'gender':i.gender,
            'place':i.place,
            'post':i.post,
            'pin':i.pin,
            'district':i.district,
            'state':i.state,
            'proof':i.proof,
            'photo':i.photo,
            'qualification':i.qualification,

        })

    return JsonResponse({'status': 'ok','data':l})

def parentviewschedule(request):

    sid=request.POST['sid']
    abc = Schedule.objects.filter(PSYCHIATRIST_id=sid)
    l = []
    for i in abc:
        l.append({
            'id':i.id,
            'date':i.date,
            'fromtime':i.fromtime,
            'totime':i.totime,
        })

    return JsonResponse({'status': 'ok','data':l})

def parentviewappoinment(request):

    lid=request.POST['lid']
    abc = Appointment.objects.filter(PARENT__LOGIN_id=lid)
    l = []
    for i in abc:
         l.append({
             'id':i.id,
            'date':i.date,
            'status':i.status,
            'report':i.report,

        })

    return JsonResponse({'status': 'ok','data':l})

def parentsentfeedback(request):

    lid=request.POST['lid']
    feedback=request.POST['feedback']
    ob=feedback()
    ob.PARENT=Parent.objects.get(LOGIN=lid)
    ob.date=datetime.now().today()
    ob.feedback=feedback
    ob.save()

    return JsonResponse({'status': 'ok'})


def parenttakeappoinment(request):

    lid=request.POST['lid']
    sid=request.POST['sid']
    report=request.POST['report']

    import datetime
    import base64
    date = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    a=base64.b64decode(report)
    fh=open("C:\\Users\\fathi\\PycharmProjects\\Emotiontracker\\media\\report\\"+date+".jpg","wb")
    path='/media/report/'+date+".jpg"
    fh.write(a)
    fh.close()



    ob=Appointment()
    ob.SCHEDULE_id=sid
    ob.PARENT = Parent.objects.get(LOGIN=lid)
    ob.date = datetime.datetime.now().today()
    ob.status='pending'
    ob.report=path
    ob.save()

    return JsonResponse({'status': 'ok'})





def parentviewfeedback(request):

    lid=request.POST['lid']
    abc = feedback.objects.filter(PARENT__LOGIN_id=lid)
    l = []
    for i in abc:
        l.append({
            'id':i.id,
            'date':i.date,
            'feedback':i.feedback,

        })

    return JsonResponse({'status': 'ok','data':l})

def parentsentcompliant(request):


    lid=request.POST['lid']
    complaint=request.POST['complaint']
    ob=Complaint()
    ob.PARENT=Parent.objects.get(LOGIN=lid)
    ob.date=datetime.now().today()
    ob.complaint=complaint
    ob.status='pending'
    ob.replay='pending'
    ob.save()
    return JsonResponse({'status': 'ok'})

def parentviewreplay(request):

    lid=request.POST['lid']
    abc = Complaint.objects.filter(PARENT__LOGIN_id=lid)
    l = []
    for i in abc:
        l.append({
            'id':i.id,
            'date':i.date,
            'complaint':i.complaint,
            'status':i.status,
            'reply':i.reply,

        })

    return JsonResponse({'status': 'ok','data':l})

def parentviewstaff(request):

    abc = Parent.objects.all()
    l = []
    for i in abc:
        l.append({
            'LOGIN':i.LOGIN,
            'name':i.name,
            'gender':i.gender,
            'dob':i.dob,
            'Email':i.Email,
            'phone':i.phone,
            'photo':i.photo,
            'qualification':i.qualification,
            'proof':i.proof,
            'place':i.place,
            'post':i.post,
            'pin':i.pin,
            'district':i.district,
            'state':i.state,

        })

    return JsonResponse({'status': 'ok'})

def viewparent_profile(request):


    lid=request.POST['lid']
    i=Parent.objects.get(LOGIN_id=lid)
    return JsonResponse({"status":"ok",
                         'id': i.id,
                         'studentname': i.studentname,
                         'studentgender': i.studentgender,
                         'studentdob': i.studentdob,
                         'studentEmail': i.studentEmail,
                         'phone': i.phone,
                         'place': i.place,
                         'POST': i.POST,
                         'pin': i.pin,
                         'district': i.district,
                         'state': i.state,
                         'parentname': i.parentname,
                         'relation': i.relation,
                         'job': i.job,
                         'studentphoto': i.studentphoto,
                         })



def staffchangepassword(request):

    lid=request.POST['lid']
    old_password = request.POST['textfield']
    new_password = request.POST['textfield2']
    confirm_password = request.POST['textfield3']
    lg1 = Login.objects.filter(id=lid, password=old_password)
    if lg1.exists():
        if new_password == confirm_password:
            lg2 = Login.objects.filter(id=lid, password=old_password)
            return JsonResponse({'status': 'ok'})
        else:
            return JsonResponse({'status': 'no'})
    else:
        return JsonResponse({'status': 'no'})

def staffviewprofile(request):
    lid=request.POST['lid']
    i = Staff.objects.get(LOGIN_id=lid)


    return JsonResponse({'status': 'ok',
                         'id': i.id,
                         'name': i.name,
                         'Email': i.Email,
                         'phone': i.phone,
                         'gender': i.gender,
                         'place': i.place,
                         'post': i.post,
                         'pin': i.pin,
                         'district': i.district,
                         'state': i.state,
                         'proof': i.proof,
                         'photo': i.photo,
                         'qualification': i.qualification,

                         })

def studentviewprofile(request):
    abc = Parent.objects.all()
    l = []
    for i in abc:
        l.append({
            'id':i.id,
            'studentname':i.studentname,
            'studentgender':i.studentgender,
            'studentdob':i.studentdob,
            'studentEmail':i.studentEmail,
            'phone':i.phone,
            'place':i.place,
            'POST':i.POST,
            'pin':i.pin,
            'district':i.district,
            'state':i.state,
            'parentname':i.parentname,
            'relation':i.relation,
            'job':i.job,
            'studentphoto':i.studentphoto,
            'lid':i.LOGIN.id

        })
    print(l)

    return JsonResponse({'status': 'ok','data':l})

def staffviewnotification(request):
    abc = Notification.objects.all()
    l = []
    for i in abc:
         l.append({
             'id':i.id,
             'date':i.date,
             'discription':i.discription,
             'title':i.title,
         })
    print(l,"hello")

    return JsonResponse({'status': 'ok','data':l})

def viewstudentemotion(request):
    id=request.POST['pid']
    abc = Emotion.objects.filter(PARENT_id=id)
    l = []
    for i in abc:
        l.append({
            'id': i.id,
            'date': i.date,
            'emotions': i.emotion
        })



    return JsonResponse({'status': 'ok',
                         "data":l

                         # 'id': i.id,
                         # 'date': i.date,
                         # 'emotion': i.emotion,
                         #
                         #
                         })
                         #

def viewstaffprofile(request):
    abc = Staff.objects.all()
    l = []
    for i in abc:
        l.append({
            'id': i.id,
            'lid': i.LOGIN.id,
            'name': i.name,
            'email': i.email,
            'photo': i.photo,
        })



    return JsonResponse({'status': 'ok',
                         "data":l})























def parentlogin(request):
    Username=request.POST['Username']
    Password=request.POST['Password']
    print(Username)
    LG1 = Login.objects.filter(username=Username, password=Password)
    if LG1.exists():
        LG2 = Login.objects.get(username=Username, password=Password)
        print(LG2.type)
        if LG2.type == 'parent':
            return JsonResponse({'status': 'ok','lid':LG2.id,'type':LG2.type})
        elif LG2.type=='staff':
            return JsonResponse({'status': 'ok','lid':LG2.id,'type':LG2.type})
        else:
            return JsonResponse({'status': 'no'})
    else:
        return JsonResponse({'status': 'no'})


def parentchangepswdnew(request):
    lid=request.POST['lid']
    old_password = request.POST['oldpassword']
    new_password = request.POST['newpassword']
    confirm_password = request.POST['confirmpassword']
    lg1 = Login.objects.filter(id=lid, password=old_password)
    if lg1.exists():
        Login.objects.get(id=lid, password=old_password)
        if new_password == confirm_password:
            lg2 = Login.objects.filter(id=lid).update(password=confirm_password)
            return JsonResponse({'status': 'ok'})
        else:
            return JsonResponse({'status': 'no'})
    else:
        return JsonResponse({'status': 'no'})

def parentviewemotion(request):
    lid=request.POST['lid']
    abc = Emotion.objects.filter(PARENT__LOGIN_id=lid)

    l = []
    for i in abc:
        l.append({
            'id':i.id,
            'date':i.date,
            'emotions':i.emotion
        })

    print(l,"===",lid)

    return JsonResponse({'status': 'ok','data':l})

def parentviewpsychiatrist(request):
    abc=Psychiatrist.objects.all()
    l=[]
    for i in abc:
        l.append({
            'id':i.id,
            'LOGIN':i.LOGIN.id,
            'name':i.name,
            'Email':i.email,
            'phone':i.phone,
            'gender':i.gender,
            'place':i.place,
            'post':i.post,
            'pin':i.pin,
            'district':i.district,
            'state':i.state,
            'proof':i.proof,
            'photo':i.photo,
            'qualification':i.qualification,

        })

    return JsonResponse({'status': 'ok','data':l})

def parentviewschedule(request):
    sid=request.POST['sid']
    abc = Schedule.objects.filter(PSYCHIATRIST_id=sid)
    l = []
    for i in abc:
        l.append({
            'id':i.id,
            'date':i.date,
            'fromtime':i.from_time,
            'totime':i.to_time,
        })

    return JsonResponse({'status': 'ok','data':l})

def parentviewappoinment(request):
    lid=request.POST['lid']
    abc = Appointment.objects.filter(PARENT__LOGIN_id=lid)
    l = []
    for i in abc:
         l.append({
             'id':i.id,
            'date':i.Date,
            'status':i.status,
            'report':i.report,
            'psychiatrist':i.SCHEDULE.PSYCHIATRIST.name,
             'from_time':i.SCHEDULE.from_time,
             'to_time':i.SCHEDULE.to_time,

        })

    return JsonResponse({'status': 'ok','data':l})

def parentsentfeedback(request):
    lid=request.POST['lid']
    fe=request.POST['feedback']
    ob=feedback()
    ob.PARENT=Parent.objects.get(LOGIN=lid)
    ob.date=datetime.now().today()
    ob.feedback=fe
    ob.save()

    return JsonResponse({'status': 'ok'})


def parenttakeappoinment(request):
    lid=request.POST['lid']
    sid=request.POST['sid']
    report=request.POST['report']

    import datetime
    import base64
    date = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    a=base64.b64decode(report)
    fh=open("C:\\Users\\USER\\PycharmProjects\\Emotiontracker\\media\\report\\"+date+".jpg","wb")
    path='/media/report/'+date+".jpg"
    fh.write(a)
    fh.close()



    ob=Appointment()
    ob.SCHEDULE_id=sid
    ob.PARENT = Parent.objects.get(LOGIN=lid)
    ob.Date = datetime.datetime.now().today()
    ob.status='pending'
    ob.report=path
    ob.save()

    return JsonResponse({'status': 'ok'})





def parentviewfeedback(request):
    lid=request.POST['lid']
    abc = feedback.objects.filter(PARENT__LOGIN_id=lid)
    l = []
    for i in abc:
        l.append({
            'id':i.id,
            'date':i.date,
            'feedback':i.feedback,

        })

    return JsonResponse({'status': 'ok','data':l})

def parentsentcompliant(request):
    lid=request.POST['lid']
    complaint=request.POST['complaint']
    ob=Complaint()
    ob.PARENT=Parent.objects.get(LOGIN=lid)
    ob.date=datetime.now().today()
    ob.complaint=complaint
    ob.status='pending'
    ob.replay='pending'
    ob.save()
    return JsonResponse({'status': 'ok'})

def parentviewreplay(request):
    lid=request.POST['lid']
    abc = Complaint.objects.filter(PARENT__LOGIN_id=lid)
    l = []
    for i in abc:
        l.append({
            'id':i.id,
            'date':i.date,
            'complaint':i.complaint,
            'status':i.status,
            'reply':i.replay,

        })

    return JsonResponse({'status': 'ok','data':l})

def parentviewstaff(request):
    abc = Parent.objects.all()
    l = []
    for i in abc:
        l.append({
            'LOGIN':i.LOGIN,
            'name':i.name,
            'gender':i.gender,
            'dob':i.dob,
            'Email':i.Email,
            'phone':i.phone,
            'photo':i.photo,
            'qualification':i.qualification,
            'proof':i.proof,
            'place':i.place,
            'post':i.post,
            'pin':i.pin,
            'district':i.district,
            'state':i.state,

        })

    return JsonResponse({'status': 'ok'})

def viewparent_profile(request):
    lid=request.POST['lid']
    i=Parent.objects.get(LOGIN_id=lid)
    return JsonResponse({"status":"ok",
                         'id': i.id,
                         'studentname': i.studentname,
                         'studentgender': i.studentgender,
                         'studentdob': i.dob,
                         'studentEmail': i.studentemail,
                         'phone': i.phone,
                         'place': i.place,
                         'POST': i.POST,
                         'pin': i.pin,
                         'district': i.district,
                         'state': i.state,
                         'parentname': i.parentname,
                         'relation': i.relation,
                         'job': i.job,
                         'studentphoto': i.studentphoto,
                         })



def staffchangepassword(request):
    lid=request.POST['lid']
    old_password = request.POST['textfield']
    new_password = request.POST['textfield2']
    confirm_password = request.POST['textfield3']
    lg1 = Login.objects.filter(id=lid, password=old_password)
    if lg1.exists():
        if new_password == confirm_password:
            lg2 = Login.objects.filter(id=lid, password=old_password)
            return JsonResponse({'status': 'ok'})
        else:
            return JsonResponse({'status': 'no'})
    else:
        return JsonResponse({'status': 'no'})

def staffviewprofile(request):
    lid=request.POST['lid']
    i = Staff.objects.get(LOGIN_id=lid)


    return JsonResponse({'status': 'ok',

                         'id': i.id,
                         'name': i.name,
                         'Email': i.email,
                         'dob': i.dob,
                         'phone': i.phone,
                         'gender': i.gender,
                         'place': i.place,
                         'post': i.post,
                         'pin': i.pin,
                         'district': i.distric,
                         'state': i.state,
                         'proof': i.proof,
                         'photo': i.photo,
                         'qualification': i.qualification,

                         })

def studentviewprofile(request):
    abc = Parent.objects.all()
    l = []
    for i in abc:
        l.append({
            'id':i.id,
            'LOGIN_id': i.LOGIN.id,
            'studentname':i.studentname,
            'studentgender':i.studentgender,
            'dob':i.dob,
            'studentemail':i.studentemail,
            'phone':i.phone,
            'place':i.place,
            'POST':i.POST,
            'pin':i.pin,
            'district':i.district,
            'state':i.state,
            'parentname':i.parentname,
            'relation':i.relation,
            'job':i.job,
            'studentphoto':i.studentphoto,

        })

    return JsonResponse({'status': 'ok','data':l})



# def viewstudentemotion(request):
#     id=request.POST['pid']
#     i = Emotion.objects.get(PARENT_id=id)
#
#
#     return JsonResponse({'status': 'ok',
#
#                          'id': i.id,
#                          'date': i.date,
#                          'emotion': i.emotion,
#
#
#                          })
#



def  andriodchatinsertion(request):

    FROM_id = request.POST["FROM_id"]
    TO_id= request.POST["TO_id"]
    message = request.POST["message"]

    s = chat()
    s.FROM_id = FROM_id
    s.TO_id = TO_id
    s.message = message
    s.date=datetime.now()
    s.save()

    return JsonResponse({'status':'ok',})

def  viewandriodchatinsertion(request):

    FROM_id = request.POST["FROM_id"]
    TO_id = request.POST["TO_id"]

    print(FROM_id)
    print(TO_id)
    from django.db.models import Q
    data=chat.objects.filter(Q(FROM_id=FROM_id,TO_id=TO_id)|(Q(TO_id=FROM_id,FROM_id=TO_id)))

    l = []
    for i in data:
        l.append({
            'id': i.id,
            'FROM': i.FROM.id,
            'TO': i.TO.id,
            'message': i.message,
            'date': i.date,


        })

    return JsonResponse({'status': 'ok', 'data':l})

def consulted_POST(request,id):
    status=request.POST['status']
    Appointment.objects.filter(id=id).update(status=status)
    sid=Appointment.objects.get(id=id).SCHEDULE_id
    return HttpResponse(f"""<script>alert("Updated");window.location='/myapp/viewappoinment/{sid}'</script>""")
















































    
    

    
    
