import os                                                                                                                                                                        
from django.urls                   import reverse
from django.contrib.sitemaps.views import sitemap
from django.contrib                import sitemaps
from .urls                         import app_name
 
class StaticViewSitemap(sitemaps.Sitemap):
 
   priority = 0.5
   changefreq = 'weekly'
 
   def items(self):
      return ['index', 'about', 'contributions', 'applications', 'signup', 'signin']
 
   def location(self, item):

      return reverse(app_name + ':' + item)

