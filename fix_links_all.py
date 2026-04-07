import re

files = ['index.html', 'campaigns.html', 'analytics.html', 'services.html', 'contact.html']

for file in files:
    with open(file, 'r') as f:
        content = f.read()

    # Define standard mappings for nav text to links
    links_map = {
        'Dashboard': 'index.html',
        'Home': 'index.html',
        'Overview': 'index.html',
        'Campaigns': 'campaigns.html',
        'Analytics': 'analytics.html',
        'Audience': 'analytics.html',
        'Services': 'services.html',
        'Contact': 'contact.html',
        'Support': 'contact.html'
    }

    # First, let's just aggressively replace hrefs based on the text inside the <a> tag
    for text, link in links_map.items():
        # Match <a> tags containing the specific text (case-insensitive) and replace their href
        # This regex looks for href="..." and then ensures the inner text contains the word
        pattern = r'(<a[^>]*href=["\'])([^"\']*)(["\'][^>]*>(?:<[^>]+>)*\s*' + text + r'\s*(?:<[^>]+>)*</a>)'
        content = re.sub(pattern, r'\g<1>' + link + r'\g<3>', content, flags=re.IGNORECASE)
        
        # Also handle cases where the text might be in a span inside the a tag
        pattern_span = r'(<a[^>]*href=["\'])([^"\']*)(["\'][^>]*>.*?<span[^>]*>' + text + r'</span>.*?</a>)'
        content = re.sub(pattern_span, r'\g<1>' + link + r'\g<3>', content, flags=re.IGNORECASE)

    # Clean up any leftover `#` links that might be intended for Services or Contact
    # For services page generation, it might have "Learn More" links. We can link them to contact page.
    if file == 'services.html':
        content = re.sub(r'(<button[^>]*>.*?Learn More.*?</button>)', r'<a href="contact.html">\1</a>', content, flags=re.IGNORECASE|re.DOTALL)

    with open(file, 'w') as f:
        f.write(content)

print("Links updated.")
