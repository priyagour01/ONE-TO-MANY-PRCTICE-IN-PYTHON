from django.shortcuts import render
from.models import Student1
from.models import *
from.models import Department
from.models import Fuel
# Create your views here.

# def home(req):
#     data = Student1.objects.create(name="Priya",email="priya@gmail.com",contact=10246100352)
#     return (data)


def dep(req):
    dep =Department.objects.get(d_name='ECE')
    all_stu =dep.dep_info.all()
    print(all_stu)
    for i in all_stu:
        print(i)

def stu_1(req):
    s_data =Student1.objects.get(id=1)
    print(s_data.name)    
    print(s_data.email)    
    print(s_data.contact)    
    # print(s_data.dep_info)     
    print(s_data.d_name.d_name)
    x = s_data.d_name
    print(x.d_name)    

