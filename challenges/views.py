from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Challenge, Submission
from .forms import SubmissionForm
@login_required
def challenge_list(request):
    challenges = Challenge.objects.all()
    return render(request, 'challenges/list.html', {'challenges': challenges})


from .models import Submission
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Challenge, Submission
from .forms import SubmissionForm

from django.contrib import messages

@login_required
def challenge_detail(request, challenge_id):
    challenge = get_object_or_404(Challenge, id=challenge_id)
    if request.method == 'POST':
        form = SubmissionForm(request.POST)
        if form.is_valid():
            # Check if the solution is correct
            is_correct = form.cleaned_data['solution'] == challenge.solution

            # Create a submission
            submission = Submission(
                user=request.user,
                challenge=challenge,
                solution=form.cleaned_data['solution'],
                is_correct=is_correct
            )
            submission.save()

            # Provide feedback to the user
            if is_correct:
                messages.success(request, f"Correct! You earned {challenge.points} points.")
            else:
                messages.error(request, "Incorrect solution. Please try again.")

            # Redirect to the challenge detail page
            return redirect('challenge_detail', challenge_id=challenge.id)
    else:
        form = SubmissionForm()
    return render(request, 'challenges/detail.html', {'challenge': challenge, 'form': form})
# challenges/views.py
from django.http import HttpResponse
from django.shortcuts import get_object_or_404
from .models import Challenge

def download_file(request, challenge_id):
    challenge = get_object_or_404(Challenge, id=challenge_id)
    if challenge.file:
        response = HttpResponse(challenge.file, content_type='application/force-download')
        response['Content-Disposition'] = f'attachment; filename="{challenge.file.name}"'
        return response
    else:
        return HttpResponse("File not found.", status=404)