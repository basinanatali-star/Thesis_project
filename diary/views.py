from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404
from .models import EmotionEntry, ThoughtEntry, PlanEntry
from .forms import (
    EmotionEntryForm,
    ThoughtEntryForm,
    PlanEntryForm
)



@login_required
def entry_list(request):
    return render(request, 'diary/entry_list.html')


@login_required
def emotion_create(request):
    if request.method == 'POST':
        form = EmotionEntryForm(request.POST)

        if form.is_valid():
            entry = form.save(commit=False)
            entry.user = request.user
            entry.save()
            return redirect('saved_entries')
    else:
        form = EmotionEntryForm()

    return render(request, 'diary/emotion_form.html', {'form': form})


@login_required
def emotion_edit(request, pk):
    entry = EmotionEntry.objects.get(pk=pk, user=request.user)

    if request.method == 'POST':
        form = EmotionEntryForm(request.POST, instance=entry)

        if form.is_valid():
            form.save()
            return redirect('saved_entries')
    else:
        form = EmotionEntryForm(instance=entry)

    return render(
        request,
        'diary/emotion_form.html',
        {'form': form}
    )


@login_required
def emotion_delete(request, pk):
    entry = EmotionEntry.objects.get(pk=pk, user=request.user)

    if request.method == 'POST':
        entry.delete()
        return redirect('saved_entries')

    return render(
        request,
        'diary/entry_confirm_delete.html',
        {'entry': entry}
    )


@login_required
def thought_create(request):
    if request.method == 'POST':
        form = ThoughtEntryForm(request.POST)

        if form.is_valid():
            entry = form.save(commit=False)
            entry.user = request.user
            entry.save()
            return redirect('saved_entries')
    else:
        form = ThoughtEntryForm()

    return render(request, 'diary/thought_form.html', {'form': form})


@login_required
def thought_edit(request, pk):
    entry = ThoughtEntry.objects.get(pk=pk, user=request.user)

    if request.method == 'POST':
        form = ThoughtEntryForm(request.POST, instance=entry)

        if form.is_valid():
            form.save()
            return redirect('saved_entries')
    else:
        form = ThoughtEntryForm(instance=entry)

    return render(
        request,
        'diary/thought_form.html',
        {'form': form}
    )


@login_required
def thought_delete(request, pk):
    entry = ThoughtEntry.objects.get(pk=pk, user=request.user)

    if request.method == 'POST':
        entry.delete()
        return redirect('saved_entries')

    return render(
        request,
        'diary/entry_confirm_delete.html',
        {'entry': entry}
    )


@login_required
def plan_create(request):
    if request.method == 'POST':
        form = PlanEntryForm(request.POST)

        if form.is_valid():
            entry = form.save(commit=False)
            entry.user = request.user
            entry.save()
            return redirect('saved_entries')
    else:
        form = PlanEntryForm()

    return render(request, 'diary/plan_form.html', {'form': form})


@login_required
def plan_edit(request, pk):
    entry = PlanEntry.objects.get(pk=pk, user=request.user)

    if request.method == 'POST':
        form = PlanEntryForm(request.POST, instance=entry)

        if form.is_valid():
            form.save()
            return redirect('saved_entries')
    else:
        form = PlanEntryForm(instance=entry)

    return render(
        request,
        'diary/plan_form.html',
        {'form': form}
    )


@login_required
def plan_delete(request, pk):
    entry = PlanEntry.objects.get(pk=pk, user=request.user)

    if request.method == 'POST':
        entry.delete()
        return redirect('saved_entries')

    return render(
        request,
        'diary/entry_confirm_delete.html',
        {'entry': entry}
    )


@login_required
def saved_entries(request):
    search = request.GET.get('search', '')

    emotion_entries = EmotionEntry.objects.filter(user=request.user)
    thought_entries = ThoughtEntry.objects.filter(user=request.user)
    plan_entries = PlanEntry.objects.filter(user=request.user)

    if search:
        emotion_entries = emotion_entries.filter(
            Q(situation__icontains=search) |
            Q(emotion__icontains=search) |
            Q(thought__icontains=search)
        )

        thought_entries = thought_entries.filter(
            content__icontains=search
        )

        plan_entries = plan_entries.filter(
            content__icontains=search
        )

    return render(
        request,
        'diary/saved_entries.html',
        {
            'emotion_entries': emotion_entries,
            'thought_entries': thought_entries,
            'plan_entries': plan_entries,
            'search': search,
        }
    )


def home(request):
    return render(request, 'diary/home.html')


@login_required
def emotion_detail(request, pk):
    entry = get_object_or_404(
        EmotionEntry,
        pk=pk,
        user=request.user
    )

    return render(
        request,
        'diary/emotion_detail.html',
        {'entry': entry}
    )


@login_required
def thought_detail(request, pk):
    entry = get_object_or_404(
        ThoughtEntry,
        pk=pk,
        user=request.user
    )

    return render(
        request,
        'diary/thought_detail.html',
        {'entry': entry}
    )


@login_required
def plan_detail(request, pk):
    entry = get_object_or_404(
        PlanEntry,
        pk=pk,
        user=request.user
    )

    return render(
        request,
        'diary/plan_detail.html',
        {'entry': entry}
    )
