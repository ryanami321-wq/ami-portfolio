from django.contrib import messages
from django.http import JsonResponse
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST

from .forms import ContactForm


def _get_portfolio_context():
    """Return structured portfolio data for templates."""
    return {
        'owner': {
            'brand': 'Ami.',
            'first_name': 'Rosevelt',
            'full_name': 'Rosevelt O. Basal',
            'role': 'Computer Science Student & Website / UI Designer',
            'school': 'Palawan State University',
            'program': 'Bachelor of Science in Computer Science',
            'address': 'Panalingaan, Rizal, Palawan',
            'email': 'roseveltbasal1@gmail.com',
            'phone': '09121575295',
            'focus': 'Website and UI Design',
        },
        'hobbies': [
            {
                'title': 'Beyond the Screen',
                'description': (
                    'When I am not studying or working on technology-related activities, '
                    'I enjoy spending my free time doing things that keep me happy, creative, and balanced.'
                ),
                'tag': 'Balance & Creativity',
            },
            {
                'title': 'Playing Online Games',
                'description': (
                    'Online gaming helps me unwind and connect with friends while sharpening '
                    'teamwork, strategic thinking, and quick problem-solving under pressure.'
                ),
                'tag': 'Strategy & Teamwork',
            },
            {
                'title': 'Cooking',
                'description': (
                    'I love preparing food, experimenting with new recipes, and crafting delicious meals. '
                    'Cooking lets me express creativity and enjoy the craft of making something from scratch.'
                ),
                'tag': 'Culinary Craft',
            },
        ],
        'projects': [
            {
                'id': 'psu-student-hub',
                'title': 'PSU Student Portal Redesign',
                'category': 'UI Design',
                'category_slug': 'ui',
                'year': '2026',
                'summary': (
                    'A clean, mobile-first academic dashboard concept designed in Figma to simplify '
                    'course schedules, announcements, and grade tracking for university students.'
                ),
                'details': (
                    'Focused on uncluttered hierarchy, accessible contrast, and effortless navigation. '
                    'Built a modular component library with soft rounded cards, responsive grids, and quick-action pills.'
                ),
                'stack': ['Figma', 'UI/UX', 'Design System'],
                'accent': 'lavender',
                'live_label': 'Case Study',
            },
            {
                'id': 'palawan-eco-guide',
                'title': 'Palawan Eco-Tourism Web Guide',
                'category': 'Web Development',
                'category_slug': 'web',
                'year': '2026',
                'summary': (
                    'A responsive discovery site highlighting sustainable destinations across Rizal and '
                    'Southern Palawan with interactive filtering and fast static asset delivery.'
                ),
                'details': (
                    'Engineered with semantic HTML5, modern CSS Grid, and vanilla JavaScript filtering. '
                    'Optimized image loading and mobile tap targets for travelers on the go.'
                ),
                'stack': ['HTML5', 'CSS3', 'JavaScript'],
                'accent': 'rose',
                'live_label': 'Web App',
            },
            {
                'id': 'django-contact-cms',
                'title': 'Minimal Portfolio & Inquiry Engine',
                'category': 'Full-Stack',
                'category_slug': 'web',
                'year': '2026',
                'summary': (
                    'A Django 5.0.4 + SQLite personal platform featuring CSRF-secured contact workflows, '
                    'custom typography, and WhiteNoise static optimization.'
                ),
                'details': (
                    'Combines server-side Django form validation and SQLite persistence with smooth '
                    'vanilla JavaScript fetch submissions and instant UI feedback.'
                ),
                'stack': ['Python', 'Django', 'SQLite'],
                'accent': 'ivory',
                'live_label': 'Full-Stack',
            },
            {
                'id': 'brand-motion-kit',
                'title': 'Creator Visual & Motion Kit',
                'category': 'UI & Media',
                'category_slug': 'ui',
                'year': '2025',
                'summary': (
                    'Cohesive visual identity, social thumbnails, and short-form video templates crafted '
                    'with Photoshop and modern video editing workflows.'
                ),
                'details': (
                    'Designed balanced typographic templates, color-graded visual assets, and clean '
                    'motion transitions tailored for digital storytellers.'
                ),
                'stack': ['Photoshop', 'Video Editing', 'Figma'],
                'accent': 'lavender',
                'live_label': 'Visual Kit',
            },
        ],
    }


def home(request):
    """Render the main portfolio page with the contact form."""
    context = _get_portfolio_context()
    context['form'] = ContactForm()
    return render(request, 'portfolio/index.html', context)


@require_POST
def contact_submit(request):
    """Handle contact form submissions via AJAX JSON or standard form POST."""
    is_ajax = request.headers.get('X-Requested-With') == 'XMLHttpRequest'
    form = ContactForm(request.POST)

    if form.is_valid():
        contact = form.save()
        if is_ajax:
            return JsonResponse({
                'ok': True,
                'message': f'Thank you, {contact.name}! Your message has been received.',
            })
        messages.success(request, f'Thank you, {contact.name}! Your message has been received.')
        return redirect('/#contact')

    if is_ajax:
        return JsonResponse({
            'ok': False,
            'errors': form.errors,
            'message': 'Please check the highlighted fields and try again.',
        }, status=400)

    context = _get_portfolio_context()
    context['form'] = form
    context['scroll_to_contact'] = True
    return render(request, 'portfolio/index.html', context, status=400)
