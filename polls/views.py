from django.shortcuts import render, redirect, get_object_or_404
from .models import Question, Choice
from .forms import QuestionForm, ChoiceForm
from django.db.models import F
from django.utils import timezone


def Index(request):
    question = Question.objects.order_by('-date_public').filter(date_public__lte=timezone.now())# noqa
    return render(request, "polls/index.html", {'question': question})


def Create_poll(request):
    if request.method == "POST":
        form = QuestionForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('polls:index')
    else:
        form = QuestionForm()
    return render(request, 'polls/create_poll.html', {'form': form})


def Poll(request, question_id):
    question = get_object_or_404(Question, pk=question_id, date_public__lte=timezone.now()) # noqa 
    return render(
        request,
        'polls/poll.html',
        {
            'question': question,
        },
    )


def Create_choice(request, question_id):
    question = get_object_or_404(Question, pk=question_id, date_public__lte=timezone.now()) # noqa
    if request.method == "POST":
        form = ChoiceForm(request.POST)
        if form.is_valid():
            choice = form.save(commit=False)
            choice.question = question
            choice.save()
            return redirect('polls:poll', question.id)
    else:
        form = ChoiceForm()
    return render(
        request,
        'polls/create_choice.html',
        {
            'question': question,
            'form': form,
        },
    )


def Vote(request, question_id):
    question = get_object_or_404(Question, pk=question_id,
    date_public__lte=timezone.now()) # noqa

    if request.method == 'GET':
        return render(
            request,
            'polls/poll.html',
            {
                'question': question,
            },
        )
    try:
        select_choice = get_object_or_404(Choice, pk=request.POST['choice'], question_id=question_id) # noqa
    except (KeyError, Choice.DoesNotExist):
        return render(
            request,
            'polls/poll.html',
            {
                'question': question,
                'message_error': 'select an option',
            },
        )
    else:
        select_choice.vote = F('vote') + 1
        select_choice.save()
        return redirect('polls:result', question.id)


def Result(request, question_id):
    question = get_object_or_404(Question, pk=question_id, date_public__lte=timezone.now()) # noqa
    return render(request, 'polls/result.html', {'question': question})


def Edit_poll(request):
    question = Question.objects.order_by('-date_public').filter(date_public__lte=timezone.now())# noqa
    return render(request, "polls/edit_poll.html", {'question': question})


def Rename_poll(request, question_id):
    question = get_object_or_404(Question, pk=question_id, date_public__lte=timezone.now()) # noqa
    if request.method == 'POST':
        form = QuestionForm(request.POST, instance=question)
        if form.is_valid():
            form.save()
            return redirect('polls:edit_poll')
    else:
        form = QuestionForm(instance=question)
    return render(request, 'polls/rename_poll.html', {'question': question, 'form': form}) # noqa


def Delete_poll(request, question_id):
    question = get_object_or_404(Question, pk=question_id, date_public__lte=timezone.now()) # noqa
    if request.method == 'POST':
        question.delete()
        return redirect('polls:edit_poll')
    return render(request, 'polls/delete_poll.html', {'question': question})


def Edit_choice(request, question_id):
    question = get_object_or_404(Question, pk=question_id, date_public__lte=timezone.now()) # noqa
    return render(request, 'polls/edit_choice.html', {'question': question})


def Rename_choice(request, question_id, choice_id):
    question = get_object_or_404(Question, pk=question_id, date_public__lte=timezone.now()) # noqa
    choice = get_object_or_404(Choice, pk=choice_id, question_id=question_id)
    if request.method == 'POST':
        form = ChoiceForm(request.POST, instance=choice)
        if form.is_valid():
            form.save()
            return redirect('polls:edit_choice', question.id)
    else:
        form = ChoiceForm(instance=choice)
    return render(
        request,
        'polls/rename_choice.html',
        {
            'form': form,
            'question': question,
            'choice': choice,
        }
    )


def delete_choice(request, question_id, choice_id):
    question = get_object_or_404(Question, pk=question_id, date_public__lte=timezone.now()) # noqa
    choice = get_object_or_404(Choice, pk=choice_id, question_id=question_id)
    if request.method == 'POST':
        choice.delete()
        return redirect('polls:edit_choice', question.id)
    return render(
        request,
        'polls/delete_choice.html',
        {
            'question': question,
            'choice': choice,
        },
    )
