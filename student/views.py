from django.shortcuts import render ,redirect
from .models import Student,Marks
# Create your views here.


def add_student(request):
    if request.method == "POST":
        roll = request.POST['roll']
        name = request.POST['name']
        age = request.POST['age']
        course = request.POST['course']
        Student.objects.create(
            roll = roll,
            name = name,
            age = age,
            course = course,
        )
    return render(request,'add_student.html')

def add_marks(request):
    if request.method == "POST":
        roll = request.POST['roll']
        student = Student.objects.get(roll=roll)
        telugu = request.POST['telugu']
        english = request.POST['telugu']
        maths = request.POST['telugu']
        science = request.POST['telugu']

        Marks.objects.create( 
            student = student,
            telugu = telugu,
            english = english,
            maths = maths,
            science = science,
        )
    return render(request,'add_marks.html')

def view_student(request):
    student = None
    marks = None
    if request.method == "POST":
        roll = request.POST['roll']
        try:
            student = Student.objects.get(roll = roll)
            marks = Marks.objects.get(student = student)
        except:
            student = None
            marks = None
    return render(request,'view_student.html',{'student':student,'marks':marks})



def edit_details(request):

    student = None
    marks = None
    error = None
    success = None

    if request.method == "POST":

        action = request.POST.get('action')
        roll = request.POST.get('roll')

        if action == "search":

            try:
                student = Student.objects.get(roll=roll)

                # Use student instead of roll
                marks = Marks.objects.filter(student=student).first()

            except Student.DoesNotExist:
                error = "Student not found!"

        elif action == "update":

            try:
                student = Student.objects.get(roll=roll)

                # Update student details
                student.name = request.POST.get('name')
                student.age = request.POST.get('age')
                student.course = request.POST.get('course')

                student.save()

                # Get or create marks using student ForeignKey
                marks, created = Marks.objects.get_or_create(
                    student=student
                )

                marks.telugu = request.POST.get('telugu')
                marks.english = request.POST.get('english')
                marks.maths = request.POST.get('maths')
                marks.science = request.POST.get('science')

                marks.save()

                success = "Student details updated successfully!"

            except Student.DoesNotExist:
                error = "Student not found!"

    return render(request, 'edit_details.html', {
        'student': student,
        'marks': marks,
        'error': error,
        'success': success
    })
