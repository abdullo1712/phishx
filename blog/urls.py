from django.urls import path
from . import views

app_name = 'blog'
urlpatterns = [
    path('', views.HomeView.as_view(), name='index'),
    path('about/', views.AboutView.as_view(), name='about'),
    path('service/', views.ServiceView.as_view(), name='service'),
    path('contact/', views.ContactView.as_view(), name='contact'),
    path('blog/', views.BlogList.as_view(), name='blog_list'),
    path('blog/<slug:slug>/', views.BlogDetailView.as_view(), name='blog_detail'),
    path('service/check-url/', views.SafeLinkCheckView.as_view(), name='check-url'),
    path('service/whois/', views.whois_lookup, name='whois'),
    path('service/password/', views.password, name='password'),

    path('blog/', views.AboutView.as_view(), name='whois_lookup'),
    path('blog/', views.AboutView.as_view(), name='url_check'),
    path('blog/', views.AboutView.as_view(), name='email_check'),
    path('blog/', views.AboutView.as_view(), name='news'),
    path('blog/', views.AboutView.as_view(), name='shortlink_check'),
    path('blog/', views.AboutView.as_view(), name='password_check'),
    path('industries/', views.industries_view, name='industries'),

]
