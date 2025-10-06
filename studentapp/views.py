from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login as auth_login
from django.shortcuts import render, redirect, get_object_or_404
from .models import Student, Subject, Question, Option, ExamAttempt
# from .forms import StudentForm
from django.contrib import messages
import random
from django.contrib.auth.views import LoginView
from django.contrib.auth.models import User
from django.contrib.auth import authenticate

def home(request):
    return render(request, 'studentapp/home.html')

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Add a success message
            messages.success(request, 'Registration successful! Please login with your credentials.')
            # Redirect to login page
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'studentapp/register.html', {'form': form})

class CustomLoginView(LoginView):
    template_name = 'studentapp/login.html'
    
    def form_invalid(self, form):
        # Instead of checking if user exists, just return a generic error
        return self.render_to_response(self.get_context_data(form=form, password_incorrect=True))
    
    def get_success_url(self):
        from django.urls import reverse
        return reverse('test-subject-select')

def test_subject_select(request):
    subjects = Subject.objects.all()
    return render(request, 'studentapp/test_subject_select.html', {'subjects': subjects})

def test_rules(request, subject_id):
    subject = get_object_or_404(Subject, id=subject_id)
    if request.method == 'POST':
        return redirect('take-test', subject_id=subject.id)
    return render(request, 'studentapp/test_rules.html', {'subject': subject})

def take_test(request, subject_id):
    subject = get_object_or_404(Subject, id=subject_id)
    questions = list(Question.objects.filter(subject=subject))
    random.shuffle(questions)
    questions = questions[:10]  # Limit to 10 questions per test
    # Store question IDs in session for scoring
    request.session['test_question_ids'] = [q.id for q in questions]
    request.session['test_subject_id'] = subject.id
    return render(request, 'studentapp/take_test.html', {'subject': subject, 'questions': questions})

def submit_test(request):
    if request.method != 'POST':
        return redirect('test-subject-select')
    question_ids = request.session.get('test_question_ids', [])
    subject_id = request.session.get('test_subject_id')
    subject = get_object_or_404(Subject, id=subject_id)
    questions = Question.objects.filter(id__in=question_ids)
    score = 0
    results = []
    for q in questions:
        selected = request.POST.get(f'question_{q.id}')
        correct_option = q.options.filter(is_correct=True).first()
        is_correct = (selected == str(correct_option.id))
        if is_correct:
            score += q.marks
        results.append({
            'question': q,
            'selected': selected,
            'correct_option': correct_option,
            'is_correct': is_correct,
        })
    total = sum(q.marks for q in questions)
    # Save exam attempt
    if request.user.is_authenticated:
        ExamAttempt.objects.create(
            user=request.user,
            subject=subject,
            score=score,
            total=total
        )
    return render(request, 'studentapp/test_result.html', {
        'subject': subject,
        'score': score,
        'total': total,
        'results': results,
    })

@login_required
def exam_history(request):
    attempts = ExamAttempt.objects.filter(user=request.user).order_by('-taken_at')
    return render(request, 'studentapp/exam_history.html', {'attempts': attempts})
