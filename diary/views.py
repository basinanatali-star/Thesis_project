from django.shortcuts import render, redirect

from .forms import DiaryEntryForm
from .models import DiaryEntry
from django.contrib.auth.decorators import login_required
from django.db.models import Q


@login_required
def entry_list(request):
    search = request.GET.get('search', '')

    entries = DiaryEntry.objects.filter(user=request.user)

    if search:
        entries = entries.filter(
            Q(title__icontains=search) |
            Q(content__icontains=search)
        )

    return render(
        request,
        'diary/entry_list.html',
        {'entries': entries, 'search': search}
    )


@login_required
def entry_create(request):
    if request.method == 'POST':
        form = DiaryEntryForm(request.POST)

        if form.is_valid():
            entry = form.save(commit=False)
            entry.user = request.user
            entry.save()
            return redirect('entry_list')
    else:
        form = DiaryEntryForm()

    return render(request, 'diary/entry_form.html', {'form': form})


@login_required
def entry_edit(request, pk):
    entry = DiaryEntry.objects.get(pk=pk, user=request.user)

    if request.method == 'POST':
        form = DiaryEntryForm(request.POST, instance=entry)

        if form.is_valid():
            form.save()
            return redirect('entry_list')
    else:
        form = DiaryEntryForm(instance=entry)

    return render(request, 'diary/entry_form.html', {'form': form})


@login_required
def entry_delete(request, pk):
    entry = DiaryEntry.objects.get(pk=pk, user=request.user)

    if request.method == 'POST':
        entry.delete()
        return redirect('entry_list')

    return render(request, 'diary/entry_confirm_delete.html', {'entry': entry})
