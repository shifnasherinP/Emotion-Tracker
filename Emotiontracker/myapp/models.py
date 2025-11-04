from django.db import models

# Create your models here.

class Login(models.Model):
    username=models.CharField(max_length=100)
    password=models.CharField(max_length=100)
    type=models.CharField(max_length=100)

class Parent(models.Model):
    LOGIN=models.ForeignKey(Login,on_delete=models.CASCADE)
    studentname=models.CharField(max_length=100)
    studentgender = models.CharField(max_length=100)
    dob = models.DateField()
    studentemail = models.CharField(max_length=100)
    phone = models.CharField(max_length=100)
    place = models.CharField(max_length=100)
    POST = models.CharField(max_length=100)
    pin = models.CharField(max_length=100)
    district = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    parentname = models.CharField(max_length=100)
    relation = models.CharField(max_length=100)
    job = models.CharField(max_length=100)
    studentphoto = models.CharField(max_length=300)

class Psychiatrist(models.Model):
    LOGIN=models.ForeignKey(Login,on_delete=models.CASCADE)
    name= models.CharField(max_length=100)
    email= models.CharField(max_length=100)
    phone= models.CharField(max_length=100)
    gender= models.CharField(max_length=100)
    place=models.CharField(max_length=100)
    post=models.CharField(max_length=100)
    pin=models.CharField(max_length=100)
    district= models.CharField(max_length=100)
    state=models.CharField(max_length=100)
    proof=models.CharField(max_length=100)
    photo=models.CharField(max_length=300)
    qualification=models.CharField(max_length=100)
class Staff(models.Model):
    LOGIN=models.ForeignKey(Login,on_delete=models.CASCADE)
    name=models.CharField(max_length=100)
    gender=models.CharField(max_length=100)
    dob=models.DateField(max_length=100)
    email=models.CharField(max_length=300)
    phone=models.CharField(max_length=100)
    photo=models.CharField(max_length=300)
    qualification=models.CharField(max_length=100)
    proof=models.CharField(max_length=100)
    place=models.CharField(max_length=100)
    post =models.CharField(max_length=100)
    pin=models.CharField(max_length=100)
    distric=models.CharField(max_length=100)
    state=models.CharField(max_length=100)

class Notification(models.Model):
    date=models.CharField(max_length=100)
    discription=models.CharField(max_length=100)
    title=models.CharField(max_length=100)

class Complaint(models.Model):
    PARENT=models.ForeignKey(Parent,on_delete=models.CASCADE)
    date=models.CharField(max_length=100)
    complaint=models.CharField(max_length=100)
    status=models.CharField(max_length=100)
    replay=models.CharField(max_length=100)

class feedback(models.Model):
    PARENT=models.ForeignKey(Parent,on_delete=models.CASCADE)
    date=models.CharField(max_length=100)
    feedback=models.CharField(max_length=100)

class Emotion(models.Model):
    PARENT=models.ForeignKey(Parent,on_delete=models.CASCADE)
    date=models.CharField(max_length=100)
    emotion=models.CharField(max_length=100)

class chat(models.Model):
    FROM=models.ForeignKey(Login,on_delete=models.CASCADE,related_name="fromc")
    TO=models.ForeignKey(Login,on_delete=models.CASCADE,related_name="toc")
    message=models.CharField(max_length=1000)
    date=models.CharField(max_length=100)

class Schedule(models.Model):
    PSYCHIATRIST=models.ForeignKey(Psychiatrist,on_delete=models.CASCADE)
    date=models.CharField(max_length=100)
    from_time=models.CharField(max_length=100)
    to_time=models.CharField(max_length=100)

class Appointment(models.Model):
    SCHEDULE=models.ForeignKey(Schedule,on_delete=models.CASCADE)
    PARENT=models.ForeignKey(Parent,on_delete=models.CASCADE)
    status=models.CharField(max_length=100)
    Date=models.DateField()
    report=models.CharField(max_length=400,default="")























