from django.urls                         import reverse
from django.views                        import generic
from datetime                            import date
from web.webmodels.Application           import Application
from django.http                         import HttpResponse
from django.shortcuts                    import render, redirect

def scrumboard(request, scrum_type):

   from web.urls import DB_SCRUM_TYPES
   from web.urls import DB_APP_TYPES 

   from web.urls import DB_STATUS_TYPE_ACTIVE
   from web.urls import DB_STATUS_TYPE_QUEUED
   from web.urls import DB_STATUS_TYPE_EXPIRED

   if scrum_type not in DB_APP_TYPES:
      pass 

   today = date.today()

   meta         = []
   user         = request.user
   scrum        = DB_SCRUM_TYPES[scrum_type]

   sprint_id = scrum.get_current_sprint_id() 
   applications = Application.objects.filter(app_type = scrum) 

   for idx in range(5):
      apps = []
      sprint = scrum.get_sprint_info(sprint_id + idx)
      for application in applications:
         if application.get_sprint() == sprint_id + idx: 
            apps.append(application)
      meta.append((sprint, apps)) 

   return render(request, 'accounts/scrumboard.html', {
         'meta'                      : meta,
         'today'                     : today,
         'scrum_type'                : scrum_type, 
      }
   )
