from django.urls                         import reverse
from django.views                        import generic
from datetime                            import date
from django.http                         import HttpResponse
from django.shortcuts                    import render, redirect

def about_view(request): 

   return render(request, 'about.html', 
      {'page' : 'about',}
      )
