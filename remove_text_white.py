import glob

html_files = glob.glob('*.html')
for file_path in html_files:
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # We remove text-white from the footer logo anchor class
    new_content = content.replace('class="navbar-brand navbar-brand-custom mb-3 d-inline-block text-white"', 'class="navbar-brand navbar-brand-custom mb-3 d-inline-block"')
    
    if new_content != content:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(new_content)
        print(f"Updated {file_path}")
