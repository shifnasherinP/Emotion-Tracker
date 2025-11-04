"""
URL configuration for Emotiontracker project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from myapp import views

urlpatterns = [
   path("logout/",views.logout),
   path("login/",views.login),
   path("login_post/",views.login_post),
   path("adminhome/",views.adminhome),
   path("addparent/", views.addparent),
   path("addparent_post/", views.addparent_post),
   path("viewparent/",views.viewparent),
   path("viewparent_post/",views.viewparent_post),
   path("editparent/<id>",views.editparent),
   path("editparent_post/",views.editparent_post),
   path("deleteparent/<id>",views.deleteparent),
   path("addpsychiatrist/",views.addpsychiatrist),
   path("addpsychiatrist_post/",views.addpsychiatrist_post),
   path("viewpsychiatrist/",views.viewpsychiatrist),
   path("viewpsychiatrist_post/",views.viewpsychiatrist_post),
   path("editpsychiatrist/<id>",views.editpsychiatrist),
   path("editpsychiatrist_post/",views.editpsychiatrist_post),
   path("deletepsychiatrist/<id>",views.deletepsychiatrist),
   path("addemotion/",views.addemotion),
   path("addemotion_post/",views.addemotion_post),
   path("viewemotion/",views.viewemotion),
   path("viewemotion_post/",views.viewemotion_post),
   path("editemotion/",views.editemotion),
   path("editemotion_post/",views.editemotion_post),
   path("addnotification/",views.addnotification),
   path("addnotification_post/",views.addnotification_post),
   path("viewnotification/",views.viewnotification),
   path("viewnotification_post/",views.viewnotification_post),
   path("editnotification/",views.editnotification),
   path("editnotification_post/",views.editnotification_post),
   path("deletenotification/<id>",views.deletenotification),
   path("addstaff/",views.addstaff),
   path("addstaff_post/",views.addstaff_post),
   path("viewstaff/",views.viewstaff),
   path("viewstaff_post/",views.viewstaff_post),
   path("editstaff/<id>",views.editstaff),
   # path("editstaff/<id>",views.editstaff),
   path("edit_staff_post/",views.edit_staff_post),
   path("deletestaff/<id>",views.deletestaff),
   path("addfeedback/",views.addfeedback),
   path("addfeedback_post/",views.addfeedback_post),
   path("viewfeedback/",views.viewfeedback),
   path("viewfeedback_post/",views.viewfeedback_post),
   path("editfeedback/",views.editfeedback),
   path("editfeedback_post/",views.editfeedback_post),
   path("addcomplaint/",views.addcomplaint),
   path("addcomplaint_post/",views.addcomplaint_post),
   path("viewcomplaint/",views.viewcomplaint),
   path("viewcomplaint_post/",views.viewcomplaint_post),
   path("editcomplaint/",views.editcomplaint),
   path("editcomplaint_post/",views.editcomplaint_post),
   path("sendreply/<id>",views.sendreply),
   path("sendreply_post/<id>",views.sendreply_post),
   path("changepassword/",views.changepassword),
   path("changepassword_post/",views.changepassword_post),


   ##=============

   path("psychhome/",views.psychhome),
   path("viewprofile/",views.viewprofile),
   path("editviewprofile/",views.editviewprofile),
   path("editviewprofile_post/",views.editviewprofile_post),
   path("addchat_post/",views.addchat_post),
   path("viewchat/",views.viewchat),
   path("viewchat_post/",views.viewchat_post),
   path("editchat/",views.editchat),
   path("editchat_post/",views.editchat_post),
   path("addschedule/",views.addschedule),
   path("addschedule_post/",views.addschedule_post),
   path("viewschedule/",views.viewschedule),
   path("viewschedule_post/",views.viewschedule_post),
   path("editschedule/<id>",views.editschedule),
   path("editschedule_post/",views.editschedule_post),
   path("deleteshedule/<id>",views.deleteshedule),
   path("addappoinment/",views.addappoinment),
   path("addappoinment_post/",views.addappoinment_post),
   path("viewappoinment/<sid>",views.viewappoinment),
   path("viewappoinment_post/",views.viewappoinment_post),

   path("uploadreport/<id>",views.uploadreport),
   path("uploadreport_post/",views.uploadreport_post),

   path("editappoinment/",views.editappoinment),
   path("editappoinment_post/",views.editappoinment_post),
   path("psyaddemotion/",views.addemotion),
   path("psyaddemotion_post/",views.addemotion_post),
   path("psyviewemotion/",views.psyviewemotion),
   path("psyviewemotion_post/",views.psyviewemotion_post),
   path("psyeditemotion/",views.editemotion),
   path("psyeditemotion_post/",views.editemotion_post),
   path("psychangepassword/",views.psychangepassword),
   path("psychangepassword_post/",views.psychangepassword_post),
   path("psyhome/",views.psyhome),
   path("addemotion/", views.addemotion),
   path("addemotion_post/", views.addemotion_post),
   path("viewemotion/", views.viewemotion),
   path("viewemotion_post/", views.viewemotion_post),
   path("editemotion/", views.editemotion),
   path("editemotion_post/", views.editemotion_post),
   path("editviewprofile_post/", views.editviewprofile_post),
   path("addchat/", views.addchat),
   path("addchat_post/", views.addchat_post),
   path("viewchat/", views.viewchat),
   path("viewchat_post/", views.viewchat_post),
   path("editchat/", views.editchat),
   path("editchat_post/", views.editchat_post),
   path("addpsychiatrist/",views.addpsychiatrist),
   path("addpsychiatrist_post/",views.addpsychiatrist_post),
   path("viewpsychiatrist/",views.viewpsychiatrist),
   path("viewpsychiatrist_post/",views.viewpsychiatrist_post),
   path("editpsychiatrist/",views.editpsychiatrist),
   path("editpsychiatrist_post/",views.editpsychiatrist_post),
   path("addschedule/", views.addschedule),
   path("addschedule_post/", views.addschedule_post),
   path("viewschedule/", views.viewschedule),
   path("viewschedule_post/", views.viewschedule_post),
   path("editschedule/", views.editschedule),
   path("editschedule_post/", views.editschedule_post),
   path("addappoinment/", views.addappoinment),
   path("addappoinment_post/", views.addappoinment_post),
    path("editappoinment/", views.editappoinment),
   path("editappoinment_post/", views.editappoinment_post),
   path("addfeedback/", views.addfeedback),
   path("addfeedback_post/", views.addfeedback_post),
   path("viewfeedback/", views.viewfeedback),
   path("viewfeedback_post/", views.viewfeedback_post),
   path("editfeedback/", views.editfeedback),
   path("editfeedback_post/", views.editfeedback_post),
   path("addcomplaint/", views.addcomplaint),
   path("addcomplaint_post/", views.addcomplaint_post),
   path("viewcomplaint/", views.viewcomplaint),
   path("viewcomplaint_post/", views.viewcomplaint_post),
   path("editcomplaint/", views.editcomplaint),
   path("editcomplaint_post/", views.editcomplaint_post),
   path("viewreply/", views.viewreply),
   path("viewreply_post/", views.viewreply_post),
   path("parent_changepassword/", views.parent_changepassword),
   path("parent_changepassword_post/", views.parent_changepassword_post),
   path("editviewprofilestaff/", views.editviewprofilestaff),
   path("editviewprofilestaff_post/", views.editviewprofilestaff_post),
   path("staffaddnotification/", views.addnotification),
   path("staffaddnotification_post/", views.addnotification_post),

   path("staffviewnotification_post/", views.viewnotification_post),
   path("staffeditnotification/", views.editnotification),
   path("staffeditnotification_post/", views.editnotification_post),
   path("addchat/", views.addchat),
   path("addchat_post/", views.addchat_post),
   path("viewchat/", views.viewchat),
   path("viewchat_post/", views.viewchat_post),
   path("editchat/", views.editchat),
   path("editchat_post/", views.editchat_post),
   path("addemotion/", views.addemotion),
   path("addemotion_post/", views.addemotion_post),
   path("viewemotion/", views.viewemotion),
   path("viewemotion_post/", views.viewemotion_post),
   path("editemotion/", views.editemotion),
   path("editemotion_post/", views.editemotion_post),
   path("staff_changepassword/", views.staff_changepassword),
   path("staff_changepassword_post/", views.staff_changepassword_post),







    path("parentlogin/",views.parentlogin),

    path("parentchangepswdnew/",views.parentchangepswdnew),

    path("parentviewemotion/",views.parentviewemotion),

    path("parentviewpsychiatrist/",views.parentviewpsychiatrist),

    path("parentviewschedule/",views.parentviewschedule),

    path("parentviewappointment/",views.parentviewappoinment),

    path("parentsentfeedback/",views.parentsentfeedback),

    path("parentviewfeedback/",views.parentviewfeedback),

    path("parentsentcompliant/",views.parentsentcompliant),

    path("parentviewreplay/",views.parentviewreplay),

    path("parentviewstaff/",views.parentviewstaff ),

    path("parenttakeappoinment/",views.parenttakeappoinment),


    path("viewparent_profile/",views.viewparent_profile),




    path("staffchangepassword/",views.staffchangepassword),

    path("staffviewprofile/",views.staffviewprofile),

    path("studentviewprofile/",views.studentviewprofile),

    path("staffviewnotification/",views.staffviewnotification),

    path("viewstudentemotion/",views.viewstudentemotion),

   path("andriodchatinsertion/",views.andriodchatinsertion),

   path("viewandriodchatinsertion/",views.viewandriodchatinsertion),

   path("psychiatrist_chat/",views.psychiatrist_chat),

   path("psychiatristviewchat/<id>",views.psychiatristviewchat),

   path("psychiatrist_sendchat/",views.psychiatrist_sendchat),

   path("viewstaffprofile/",views.viewstaffprofile),
   path("psyAppoinment_emotionviewemotion/<id>",views.psyAppoinment_emotionviewemotion),
   path("consulted_POST/<id>",views.consulted_POST),






]