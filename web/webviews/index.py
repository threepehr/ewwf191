from django.urls                         import reverse
from django.shortcuts                    import render, redirect

def index(request):

   # latest_posts  = Post.objects.all().order_by('published_on').reverse()
   return render(request, 'index.html', 
   # return render(request, 'index.html', 
   #    {
   #       'page'         : 'index',
   #      'latest_posts' : latest_posts[:6], 
   #   }
   )

def handler404(request, exception, template_name='404.html'):
   return 'WTF'

def handler500(request, exception, template_name='404.html'):
   return 'WTF'
