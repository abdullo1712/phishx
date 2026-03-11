import pprint
from django.shortcuts import get_object_or_404

from utils.virustotal_checker import check_url_with_virustotal
from utils.extract_url_info import extract_url_info
from .models import Industry, Blog
from django.views.generic import View
from django.urls import reverse

from utils.whois_checker import get_whois_data

def password(request):
    context = {
        'title': "Parol kuchini aniqlash"
    }
    return render(request, 'password.html', context)


def whois_lookup(request):
    result = None
    domain = ""
    if request.method == "POST":
        domain = request.POST.get("domain", "").strip()
        result = get_whois_data(domain)

    context = {
        'result': result,
        'domain': domain,
    }
    return render(request, 'whois.html', context)


def industries_view(request):
    industries = Industry.objects.all()
    return render(request, 'index.html', {'industries': industries})


class HomeView(View):
    def get(self, request):
        industries = Industry.objects.all()
        blogs = Blog.objects.all()[:3]
        context = {
            'industries': industries,
            'title': "PhishX — Phishing hujumlarga qarshi himoya platformasi.",
            'blogs': blogs
        }
        return render(request, 'index.html', context)


class AboutView(View):
    def get(self, request):
        context = {
            'title': 'PhishX - Biz haqimizda'
        }
        return render(request, 'about.html', context)


class ServiceView(View):
    def get(self, request):
        industries = Industry.objects.all()

        context = {
            'industries': industries,
            'title': "PhishX — Bizning xizmatlar"
        }
        return render(request, 'service.html', context)


class ContactView(View):
    def get(self, request):
        context = {
            'title': 'PhishX - Aloqa'
        }
        return render(request, 'contact.html', context)


class BlogList(View):
    def get(self, request):
        blogs = Blog.objects.all()
        context = {
            'title': 'PhishX - Bloglar',
            'blogs': blogs
        }
        return render(request, 'blog-list.html', context)


class BlogDetailView(View):
    def get(self, request, slug):
        blog = get_object_or_404(Blog, slug=slug)
        full_url = request.build_absolute_uri(reverse('blog:blog_detail', args=[blog.slug]))
        last_blogs = Blog.objects.order_by('-created_date')[:3]
        context = {
            'title': blog.title,
            'blog': blog,
            'full_url': full_url,
            'last_blogs': last_blogs,
        }
        return render(request, 'blog-detail.html', context)


# views.py
from urllib.parse import urlparse
from django.shortcuts import render
from django.views import View


class SafeLinkCheckView(View):
    def get(self, request):
        industries = Industry.objects.all()

        url = request.GET.get('url')
        # url = 'kun'
        print('\n'*10)
        print(url)

        if not url:
            context = {
                "title": "PhishX - URL checker",
                'is_data': False,
                'success': True
            }

            return render(request, "check-url.html", context)

        # result = None
        try:
            response = check_url_with_virustotal(url)
        except Exception as e:
            response = None
            print(f'\n\n\n\nURL Checker error: {e}')

        if not response['success']:
            context = {
                "title": "PhishX - URL checker",
                'is_data': False,
                'success': False,
                'message': response['message'],
                'details': response['details'],
            }
            return render(request, "check-url.html", context)


        outgoing_links = response['data']['data']['attributes'].get('outgoing_links')
        last_analysis_results = response['data']['data']['attributes']['last_analysis_results']
        analysis_stats = response['data']['data']['attributes']['last_analysis_stats']
        safe_total = analysis_stats['harmless'] + analysis_stats['undetected']
        malicious_total = analysis_stats['malicious'] + analysis_stats['suspicious'] + analysis_stats['timeout']

        basic_info = extract_url_info(response['data'])
        pprint.pprint(basic_info)

        context = {
            'industries':industries,
            'is_data': True,
            'success': True,
            "url": url,
            'outgoing_links': outgoing_links,
            'last_analysis_results': last_analysis_results,
            'basic_info': basic_info,
            "result": response,
            "safe_total": safe_total,
            "malicious_total": malicious_total
        }

        return render(request, "check-url.html", context)
