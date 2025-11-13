from django.shortcuts import render

def employee_details(request):
    employee_detail = [
        {'name': 'John' , 'job_title': 'Software Engineer' ,  'salary': 50000 , 'is_fulltime': True },
        {'name': 'Alice', 'job_title': 'Intern' ,  'salary': 15000 , 'is_fulltime': False },
        {'name': 'Max' , 'job_title': 'Project Manager' , 'salary': 90000 , 'is_fulltime': True },
        {'name': 'Tara' , 'job_title': 'Support Staff' ,  'salary': 25000, 'is_fulltime': False }
        
    ]
    
    return render(request, 'index.html',{'employees':employee_detail})
