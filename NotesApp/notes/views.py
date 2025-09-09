from django.shortcuts import render, redirect, get_object_or_404
from .models import Note

def index(request):
    notes = Note.objects.all()
    return render(request, 'notes/index.html', {'notes': notes})

def add_note(request):
    if request.method == "POST":
        title = request.POST['title']
        content = request.POST['content']
        Note.objects.create(title=title, content=content)
        return redirect('index')
    return render(request, 'notes/add_note.html')

def update_note(request, id):
    note = get_object_or_404(Note, id=id)
    if request.method == "POST":
        note.title = request.POST['title']
        note.content = request.POST['content']
        note.save()
        return redirect('index')
    return render(request, 'notes/update_note.html', {'note': note})

def delete_note(request, id):
    note = get_object_or_404(Note, id=id)
    note.delete()
    return redirect('index')
