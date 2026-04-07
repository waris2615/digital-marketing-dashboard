import os
import re

files = ['index.html', 'campaigns.html', 'analytics.html']

for file in files:
    with open(file, 'r') as f:
        content = f.read()

    # It's tricky to exactly replace sidebar links using regex without knowing the exact HTML structure,
    # but we can try to find the standard dashboard nav items and replace their hrefs or add them if they don't exist.
    
    # Replace '#' or empty hrefs in known nav items
    content = re.sub(r'(<a[^>]*href=["\'])#(["\'][^>]*>.*?(?:Dashboard|Home|Overview).*?</a>)', r'\1index.html\2', content, flags=re.IGNORECASE)
    content = re.sub(r'(<a[^>]*href=["\'])#(["\'][^>]*>.*?Campaigns.*?</a>)', r'\1campaigns.html\2', content, flags=re.IGNORECASE)
    content = re.sub(r'(<a[^>]*href=["\'])#(["\'][^>]*>.*?Analytics.*?</a>)', r'\1analytics.html\2', content, flags=re.IGNORECASE)
    
    # Update active states (rough heuristic)
    if file == 'index.html':
        pass # content = re.sub(r'class="([^"]*)active([^"]*)"', r'class="\1\2"', content) ... this might break things. let's just do links first.

    with open(file, 'w') as f:
        f.write(content)
