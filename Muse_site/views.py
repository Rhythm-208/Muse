from django.shortcuts import render,get_object_or_404,redirect

from .Pipeline.ML import Score_Calc
from .models import Muse
from .forms import Museform

def home(request):
    return render(request,'home.html')


def score(request,muse_id):
    result = get_object_or_404(Muse, pk=muse_id, user=request.user)

    return render(request,'score.html',{'result':result})

def prev(request):
    return render(request,'prev.html')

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




