from django.shortcuts import render, get_object_or_404
from django.http import HttpResponseRedirect
from django.urls import reverse
from .models import Course, Submission, Choice, Question
from django.contrib.auth.decorators import login_required

# ... (your existing views like index, course_details, etc. should be here) ...

@login_required
def submit(request, course_id):
    """
    Handles the exam submission. Retrieves the selected choices,
    creates a Submission object, and redirects to the results page.
    """
    course = get_object_or_404(Course, pk=course_id)
    enrollment = request.user.enrollment_set.get(course=course)
    
    # Get the selected choices from the POST request
    selected_choices = []
    if request.method == 'POST':
        selected_choice_ids = request.POST.getlist('choice')
        selected_choices = Choice.objects.filter(id__in=selected_choice_ids)
        
        # Create the submission
        submission = Submission.objects.create(enrollment=enrollment)
        submission.choices.set(selected_choices)
        submission.save()
        
        return HttpResponseRedirect(reverse('onlinecourse:show_exam_result', args=(course_id, submission.id)))
    
    return HttpResponseRedirect(reverse('onlinecourse:course_details', args=(course_id,)))

@login_required
def show_exam_result(request, course_id, submission_id):
    """
    Displays the exam results, including the total score,
    and the correct/incorrect status for each question.
    """
    course = get_object_or_404(Course, pk=course_id)
    submission = get_object_or_404(Submission, pk=submission_id)
    
    # Get the choices the user submitted
    selected_ids = [choice.id for choice in submission.choices.all()]
    
    # Initialize score and results list
    total_score = 0
    results = []
    
    # Evaluate each question
    for question in course.question_set.all():
        score = question.is_get_score(selected_ids)
        total_score += score
        
        # Determine if the question was answered correctly
        is_correct = score > 0
        
        results.append({
            'question': question,
            'is_correct': is_correct,
            'score': score
        })
    
    context = {
        'course': course,
        'submission': submission,
        'total_score': total_score,
        'results': results,
    }
    
    return render(request, 'onlinecourse/exam_result_bootstrap.html', context)