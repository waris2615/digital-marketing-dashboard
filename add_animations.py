import re

files = ['index.html', 'campaigns.html', 'analytics.html', 'services.html', 'contact.html']

for file in files:
    with open(file, 'r') as f:
        content = f.read()

    # 1. Add AOS CSS in head
    if '<link rel="stylesheet" href="https://unpkg.com/aos@next/dist/aos.css" />' not in content:
        content = content.replace('</head>', '    <link rel="stylesheet" href="https://unpkg.com/aos@next/dist/aos.css" />\n</head>')

    # 2. Add AOS JS and Spline viewer at the end of body
    aos_script = """
<script src="https://unpkg.com/aos@next/dist/aos.js"></script>
<script type="module" src="https://unpkg.com/@splinetool/viewer@1.9.36/build/spline-viewer.js"></script>
<script>
  AOS.init({
    duration: 800,
    once: true,
  });
</script>
</body>
"""
    if 'AOS.init' not in content:
         content = content.replace('</body>', aos_script)

    # 3. Add AOS attributes to main structural elements (like cards, rows, sections)
    # We will try to add data-aos="fade-up" to div elements that seem to be cards or major sections.
    # A simple heuristic: divs with flex, grid, or shadow classes might be good candidates.
    
    # We don't want to animate everything, let's just animate main grid items or large blocks.
    # Let's find common container classes
    content = re.sub(r'(class="[^"]*(?:bg-\[var\(--surface-container(?:-low)?\)\]|rounded-2xl|shadow-)[^"]*")', r'\1 data-aos="fade-up" data-aos-offset="100"', content)

    # 4. Add a Spline 3D Viewer to the index.html hero section and services.html
    # In index.html, we'll try to put it at the top of the main content
    if file == 'index.html':
        spline_html = """
        <div data-aos="fade-down" style="width: 100%; height: 300px; border-radius: 1rem; overflow: hidden; margin-bottom: 2rem; position: relative;">
            <spline-viewer url="https://prod.spline.design/6Wq1Q7YGyM-iab9i/scene.splinecode"></spline-viewer>
        </div>
        """
        # Find the main content area start. Usually after the top app bar.
        # This is tricky without exact IDs. Let's try inserting it right inside the main content padding div.
        content = re.sub(r'(<main[^>]*>.*?<div[^>]*class="[^"]*p-4[^"]*"[^>]*>)', r'\1' + spline_html, content, count=1, flags=re.DOTALL)
        
    elif file == 'services.html':
        # Add a different spline to services
        spline_html = """
        <div data-aos="zoom-in" style="width: 100%; height: 400px; border-radius: 1rem; overflow: hidden; margin-bottom: 2rem; position: relative; z-index: 10;">
            <spline-viewer url="https://prod.spline.design/t-G4rTzV3c4A0K4O/scene.splinecode"></spline-viewer>
        </div>
        """
        content = re.sub(r'(<main[^>]*>.*?<div[^>]*class="[^"]*p-4[^"]*"[^>]*>)', r'\1' + spline_html, content, count=1, flags=re.DOTALL)


    with open(file, 'w') as f:
        f.write(content)

print("Animations added.")
