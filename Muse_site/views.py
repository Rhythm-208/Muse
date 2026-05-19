from django.contrib.auth.decorators import login_required
from django.shortcuts import render,get_object_or_404,redirect
from .Pipeline.ML import Score_Calc
from .models import Muse
from .forms import Museform, Userform
from django.contrib.auth import login


def home(request):
    return render(request,'home.html')

@login_required
def score(request,muse_id):
    result = get_object_or_404(Muse, pk=muse_id, user=request.user)

    return render(request,'score.html',{'result':result})
@login_required
def prev(request):
    return render(request,'prev.html')

@login_required
def upload(request):
    if request.method == 'POST':
        form = Museform(request.POST, request.FILES)
        if form.is_valid():
            Muse_ins = form.save(commit=False)

            if request.user.is_authenticated:
                Muse_ins.user = request.user

            Muse_ins.save()

            path1 = Muse_ins.photo1.path
            path2 = Muse_ins.photo2.path


            calculated_score = Score_Calc(path1, path2)

            Muse_ins.Scores = calculated_score
            Muse_ins.save()

            return redirect('score', muse_id=Muse_ins.id)
    else:
        form = Museform()
    return render(request,'upload.html',{'form':form})


def register(request):
    if request.method == 'POST':
        form = Userform(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password1'])
            user.save()
            login(request, user)
            return redirect('home')

    else:
        form = Userform()
    return render(request, 'registration/register.html',{'form':form})

