from django.shortcuts import render, redirect, get_object_or_404
from .models import Student, Reja


def home_view(request):

     return render(request,'home.html')

def studentlar_view(request):
    studentlar = Student.objects.all()
    return render(request, 'studentlar.html', {'studentlar': studentlar})


def rejalar_view(request):
    rejalar = Reja.objects.all()
    return render(request, 'rejalar.html', {'rejalar': rejalar})


def bajarilmagan_rejalar_view(request):
    rejalar = Reja.objects.filter(bajarildi=False)
    return render(request, 'rejalar.html', {'rejalar': rejalar})


def bitiruvchilar_view(request):
    studentlar = Student.objects.filter(kurs__gte=3)
    return render(request, 'studentlar.html', {'studentlar': studentlar})


def kattalar_view(request):
    studentlar = Student.objects.filter(yosh__gt=20)
    return render(request, 'studentlar.html', {'studentlar': studentlar})


def bitiruvchilar_rejalari_view(request):
    rejalar = Reja.objects.filter(student__kurs__gte=3)
    return render(request, 'rejalar.html', {'rejalar': rejalar})


def talaba_rejalari_view(request, talaba_id):
    talaba = get_object_or_404(Student, id=talaba_id)
    rejalar = Reja.objects.filter(student=talaba)
    return render(request, 'rejalar.html', {'rejalar': rejalar, 'talaba': talaba})


def reja_delete_view(request, reja_id):
    reja = get_object_or_404(Reja, id=reja_id)
    reja.delete()
    return redirect('rejalar')


def reja_add_view(request):
    if request.method == 'POST':
        sarlavha = request.POST.get('sarlavha')
        batafsil = request.POST.get('batafsil')
        sana = request.POST.get('sana')
        student_id = request.POST.get('student')
        bajarildi = request.POST.get('bajarildi') == 'on'

        student = get_object_or_404(Student, id=student_id)

        Reja.objects.create(
            sarlavha=sarlavha,
            batafsil=batafsil,
            sana=sana,
            bajarildi=bajarildi,
            student=student
        )
        return redirect('rejalar')

    studentlar = Student.objects.all()
    return render(request, 'reja_qoshish.html', {'studentlar': studentlar})