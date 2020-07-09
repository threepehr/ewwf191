from django.urls           import reverse
from django.shortcuts      import render, redirect
from web.webmodels.Scrum   import Scrum 

def index(request):

   sprints = []
   scrums = Scrum.objects.all()
   for scrum in scrums:
      idx = scrum.get_current_sprint_id()
      sprint_id          = idx+2
      sprint_name        = scrum.name
      sprint_start_day   = scrum.get_sprint_start_date(idx+2).day
      sprint_start_month = scrum.get_sprint_start_date(idx+2).month
      sprint_start_year  = scrum.get_sprint_start_date(idx+2).year
      sprints.append((sprint_name, sprint_start_day, sprint_start_month, sprint_start_year, sprint_id))

   return render(request, 'index.html', 
      { 
         'page'   : 'index',
         'sprints': sprints,
      }
   )

def handler404(request, exception, template_name='404.html'):
   return 'WTF'

def handler500(request, exception, template_name='404.html'):
   return 'WTF'
