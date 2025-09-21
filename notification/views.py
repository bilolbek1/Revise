from django.shortcuts import render
from .models import Notification
from .forms import NoteForm
from django.shortcuts import render, redirect

# Create your views here.


def notes(request):
    if request.method=='GET':
        current_user = request.user
        notes = Notification.objects.filter(user=current_user, status='active')
        count_notes = len(notes)
        context = {
            "notes": notes,
            "count_notes": count_notes
        }       
        return render(request, 'notes.html', context)
    

def create_note(request):
    if request.method=='POST':
        form = NoteForm(data=request.POST)
        if form.is_valid():
            current_user = request.user
            Notification.objects.create(
                user=current_user,
                title=form.cleaned_data['title'],
                message=form.cleaned_data['message'],
                start_time=form.cleaned_data['start_time']
            )
            return redirect('notes')
        else:
            context = {
                'form':form
            }
            return render(request, 'create_note.html', context)
    if request.method=='GET':
        form = NoteForm()

        context = {
                'form':form
        }
        return render(request, 'create_note.html', context)
    

def change_status(request):
    if request.method=='GET':
        return render(request, 'notes.html')
    elif request.method=='POST':
        user = request.user
        notes = Notification.objects.filter(user=user, status='active')
        for i in notes:
            i.status = "done"
            i.save()
        return redirect('home')    