import re

with open('C:\\Users\\PC\\.gemini\\antigravity\\scratch\\portfolio-cristian\\style.css', 'r', encoding='utf-8') as f:
    css = f.read()

# Add variables
css = css.replace(':root {', ''':root {
    --border-color: rgba(255, 255, 255, 0.05);
    --line-color: rgba(255, 255, 255, 0.1);
    --nav-bg: rgba(2, 6, 23, 0.8);
    --input-bg: rgba(2, 6, 23, 0.5);''')

# Update light theme
old_light = ''':root[data-theme="light"] {
    --bg-dark: #f8fafc;
    --bg-darker: #f1f5f9;
    --bg-card: rgba(255, 255, 255, 0.9);
    --text-main: #0f172a;
    --text-muted: #475569;
    --accent: #059669; /* Darker emerald for better contrast on light bg */
    --accent-glow: rgba(5, 150, 105, 0.2);
    --accent-secondary: #2563eb; 
}'''

new_light = ''':root[data-theme="light"] {
    --bg-dark: #f1f5f9;
    --bg-darker: #e2e8f0;
    --bg-card: rgba(248, 250, 252, 0.85);
    --text-main: #1e293b;
    --text-muted: #475569;
    --accent: #059669;
    --accent-glow: rgba(5, 150, 105, 0.2);
    --accent-secondary: #2563eb;
    --border-color: rgba(15, 23, 42, 0.15);
    --line-color: rgba(15, 23, 42, 0.15);
    --nav-bg: rgba(226, 232, 240, 0.8);
    --input-bg: rgba(255, 255, 255, 0.6);
}'''
css = css.replace(old_light, new_light)

# Replace hardcoded colors
css = css.replace('rgba(255,255,255,0.05)', 'var(--border-color)')
css = css.replace('rgba(255, 255, 255, 0.05)', 'var(--border-color)')

css = css.replace('rgba(255,255,255,0.1)', 'var(--line-color)')
css = css.replace('rgba(255, 255, 255, 0.1)', 'var(--line-color)')

css = css.replace('background: rgba(2, 6, 23, 0.8);', 'background: var(--nav-bg);')
css = css.replace('background: rgba(2, 6, 23, 0.5);', 'background: var(--input-bg);')

with open('C:\\Users\\PC\\.gemini\\antigravity\\scratch\\portfolio-cristian\\style.css', 'w', encoding='utf-8') as f:
    f.write(css)

print("CSS updated successfully")
