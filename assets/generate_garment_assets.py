#!/usr/bin/env python3
"""
Generate dual-theme SVG assets for Garment-Management repository README.
"""

import os

ASSETS_DIR = os.path.dirname(os.path.abspath(__file__))

DARK = {
    'bg': '#0d1117', 'card': '#161b22', 'border': '#30363d',
    'text': '#f0f6fc', 'text_muted': '#8b949e',
    'accent': '#e8790d', 'violet': '#a371f7', 'cyan': '#39c5cf',
    'green': '#3fb950', 'gold': '#d29922',
}

LIGHT = {
    'bg': '#ffffff', 'card': '#f6f8fa', 'border': '#d0d7de',
    'text': '#1f2328', 'text_muted': '#656d76',
    'accent': '#e8790d', 'violet': '#8250df', 'cyan': '#1b7c83',
    'green': '#2da44e', 'gold': '#9a6700',
}

def svg_header(width, height):
    return f'<svg width="{width}" height="{height}" viewBox="0 0 {width} {height}" xmlns="http://www.w3.org/2000/svg" role="img">'

def svg_footer():
    return '</svg>'

def defs_dark():
    return '''
<defs>
    <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" style="stop-color:#0d1117"/>
        <stop offset="50%" style="stop-color:#161b22"/>
        <stop offset="100%" style="stop-color:#0d1117"/>
    </linearGradient>
    <linearGradient id="accentGrad" x1="0%" y1="0%" x2="100%" y2="0%">
        <stop offset="0%" style="stop-color:#e8790d"/>
        <stop offset="50%" style="stop-color:#a371f7"/>
        <stop offset="100%" style="stop-color:#39c5cf"/>
    </linearGradient>
    <linearGradient id="cardGrad" x1="0%" y1="0%" x2="0%" y2="100%">
        <stop offset="0%" style="stop-color:#161b22"/>
        <stop offset="100%" style="stop-color:#0d1117"/>
    </linearGradient>
    <filter id="softGlow" x="-50%" y="-50%" width="200%" height="200%">
        <feGaussianBlur stdDeviation="2" result="coloredBlur"/>
        <feMerge><feMergeNode in="coloredBlur"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
</defs>'''

def defs_light():
    return '''
<defs>
    <linearGradient id="bgGrad" x1="0%" y1="0%" x2="100%" y2="100%">
        <stop offset="0%" style="stop-color:#ffffff"/>
        <stop offset="50%" style="stop-color:#f6f8fa"/>
        <stop offset="100%" style="stop-color:#ffffff"/>
    </linearGradient>
    <linearGradient id="accentGrad" x1="0%" y1="0%" x2="100%" y2="0%">
        <stop offset="0%" style="stop-color:#e8790d"/>
        <stop offset="50%" style="stop-color:#8250df"/>
        <stop offset="100%" style="stop-color:#1b7c83"/>
    </linearGradient>
    <linearGradient id="cardGrad" x1="0%" y1="0%" x2="0%" y2="100%">
        <stop offset="0%" style="stop-color:#f6f8fa"/>
        <stop offset="100%" style="stop-color:#ffffff"/>
    </linearGradient>
    <filter id="softGlow" x="-50%" y="-50%" width="200%" height="200%">
        <feGaussianBlur stdDeviation="2" result="coloredBlur"/>
        <feMerge><feMergeNode in="coloredBlur"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
</defs>'''

def generate_hero(theme, width=1200, height=300):
    t = DARK if theme == 'dark' else LIGHT
    defs = defs_dark() if theme == 'dark' else defs_light()
    return f'''{svg_header(width, height)}
{defs}
<rect width="{width}" height="{height}" fill="url(#bgGrad)"/>
<pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse">
    <path d="M 40 0 L 0 0 0 40" fill="none" stroke="{t['border']}" stroke-width="0.5" opacity="0.3"/>
</pattern>
<rect width="{width}" height="{height}" fill="url(#grid)" opacity="0.5"/>
<rect x="0" y="0" width="{width}" height="3" fill="url(#accentGrad)"/>
<circle cx="100" cy="100" r="80" fill="{t['accent']}" opacity="0.08" filter="url(#softGlow)"/>
<circle cx="100" cy="100" r="40" fill="{t['violet']}" opacity="0.12" filter="url(#softGlow)"/>
<circle cx="{width-100}" cy="{height-100}" r="60" fill="{t['cyan']}" opacity="0.08" filter="url(#softGlow)"/>
<circle cx="{width-100}" cy="{height-100}" r="30" fill="{t['violet']}" opacity="0.1" filter="url(#softGlow)"/>
<g transform="translate(80, {height//2 - 30})">
    <text x="0" y="0" font-family="'Segoe UI', -apple-system, BlinkMacSystemFont, sans-serif"
          font-size="48" font-weight="700" fill="{t['text']}" filter="url(#softGlow)">
        Garment Management System
    </text>
    <rect x="0" y="12" width="120" height="4" rx="2" fill="url(#accentGrad)"/>
    <text x="0" y="50" font-family="'Segoe UI', -apple-system, BlinkMacSystemFont, sans-serif"
          font-size="22" font-weight="400" fill="{t['text_muted']}">
        Java Swing • OOP • MVC Architecture
    </text>
    <text x="0" y="85" font-family="'Segoe UI', -apple-system, BlinkMacSystemFont, sans-serif"
          font-size="16" font-weight="400" fill="{t['accent']}" opacity="0.9">
        Inventory & Order Management with Full CRUD Operations
    </text>
</g>
<g transform="translate(80, {height - 50})">
    <g transform="translate(0, 0)">
        <a href="https://github.com/Jiad19/Garment-Management" target="_blank">
            <rect x="0" y="0" width="140" height="32" rx="6" fill="{t['card']}" stroke="{t['border']}" stroke-width="1"/>
            <text x="70" y="22" font-family="'Segoe UI', sans-serif" font-size="13" font-weight="600" fill="{t['accent']}" text-anchor="middle" dominant-baseline="central">Repository</text>
        </a>
    </g>
    <g transform="translate(150, 0)">
        <a href="https://github.com/Jiad19" target="_blank">
            <rect x="0" y="0" width="140" height="32" rx="6" fill="{t['card']}" stroke="{t['border']}" stroke-width="1"/>
            <text x="70" y="22" font-family="'Segoe UI', sans-serif" font-size="13" font-weight="600" fill="{t['violet']}" text-anchor="middle" dominant-baseline="central">Profile</text>
        </a>
    </g>
    <g transform="translate(300, 0)">
        <a href="mailto:your.email@example.com" target="_blank">
            <rect x="0" y="0" width="140" height="32" rx="6" fill="{t['card']}" stroke="{t['border']}" stroke-width="1"/>
            <text x="70" y="22" font-family="'Segoe UI', sans-serif" font-size="13" font-weight="600" fill="{t['cyan']}" text-anchor="middle" dominant-baseline="central">Contact</text>
        </a>
    </g>
</g>
<rect x="0" y="{height-3}" width="{width}" height="3" fill="url(#accentGrad)"/>
{svg_footer()}'''

def generate_section(theme, title, subtitle, icon, width=1200, height=100):
    t = DARK if theme == 'dark' else LIGHT
    defs = defs_dark() if theme == 'dark' else defs_light()
    return f'''{svg_header(width, height)}
{defs}
<rect width="{width}" height="{height}" fill="url(#bgGrad)"/>
<rect x="0" y="0" width="{width}" height="2" fill="url(#accentGrad)"/>
<g transform="translate(60, {height//2})">
    <text x="0" y="6" font-family="'Segoe UI', sans-serif" font-size="28" fill="url(#accentGrad)" dominant-baseline="central">{icon}</text>
    <text x="50" y="6" font-family="'Segoe UI', sans-serif" font-size="28" font-weight="700" fill="{t['text']}" dominant-baseline="central">{title}</text>
    <text x="50" y="38" font-family="'Segoe UI', sans-serif" font-size="14" font-weight="400" fill="{t['text_muted']}" dominant-baseline="central">{subtitle}</text>
    <rect x="50" y="48" width="250" height="2" rx="1" fill="url(#accentGrad)" opacity="0.5"/>
</g>
<rect x="0" y="{height-2}" width="{width}" height="2" fill="url(#accentGrad)"/>
{svg_footer()}'''

def generate_feature_card(theme, label, icon, accent, width=280, height=180):
    t = DARK if theme == 'dark' else LIGHT
    defs = defs_dark() if theme == 'dark' else defs_light()
    return f'''{svg_header(width, height)}
{defs}
<rect x="8" y="8" width="{width-16}" height="{height-16}" rx="16" fill="url(#cardGrad)" stroke="{t['border']}" stroke-width="1.5" filter="url(#softGlow)"/>
<rect x="8" y="8" width="4" height="{height-16}" rx="16 0 0 16" fill="{accent}"/>
<g transform="translate(40, 40)">
    <text x="{width//2 - 40}" y="0" font-size="48" text-anchor="middle" dominant-baseline="central">{icon}</text>
    <text x="{width//2 - 40}" y="60" font-family="'Segoe UI', sans-serif" font-size="20" font-weight="700" fill="{t['text']}" text-anchor="middle">{label}</text>
    <rect x="{width//2 - 40}" y="75" width="40" height="3" rx="1.5" fill="{accent}"/>
    <text x="{width//2 - 40}" y="110" font-family="'Segoe UI', sans-serif" font-size="13" font-weight="400" fill="{t['text_muted']}" text-anchor="middle" width="200">Click to explore</text>
</g>
{svg_footer()}'''

def main():
    os.makedirs(ASSETS_DIR, exist_ok=True)

    # Hero
    for theme in ['dark', 'light']:
        content = generate_hero(theme)
        with open(os.path.join(ASSETS_DIR, f'hero-{theme}.svg'), 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Generated hero-{theme}.svg")

    # Sections
    sections = [
        ('overview', 'Project Overview', 'Java Swing desktop app with MVC & OOP principles', '🏭'),
        ('features', 'Key Features', 'Inventory, Orders, Reports, and OOP demonstration', '⚡'),
        ('oop', 'OOP Concepts Demonstrated', 'Encapsulation, Inheritance, Polymorphism, Abstraction', '🧠'),
        ('architecture', 'System Architecture', 'Clean MVC separation with DAO & Factory patterns', '🏗'),
        ('tech', 'Technology Stack', 'Java 17, Swing, Maven, JUnit, OpenCSV', '🛠'),
        ('install', 'Installation & Usage', 'Simple Maven build, run with one command', '🚀'),
        ('structure', 'Project Structure', 'Organized packages: model, view, controller, dao', '📁'),
        ('screenshots', 'Screenshots', 'Application UI previews (add your own)', '📸'),
    ]

    for theme in ['dark', 'light']:
        for slug, title, subtitle, icon in sections:
            content = generate_section(theme, title, subtitle, icon)
            with open(os.path.join(ASSETS_DIR, f'section-{slug}-{theme}.svg'), 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"Generated section-{slug}-{theme}.svg")

        # Feature cards
        features = [
            ('Inventory', '📦', '#e8790d'),
            ('Orders', '📋', '#a371f7'),
            ('Reports', '📊', '#39c5cf'),
            ('OOP Concepts', '🧠', '#3fb950'),
        ]
        for label, icon, accent in features:
            content = generate_feature_card(theme, label, icon, accent)
            with open(os.path.join(ASSETS_DIR, f'feature-{label.lower().replace(" ", "-")}-{theme}.svg'), 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"Generated feature-{label.lower().replace(' ', '-')}-{theme}.svg")

    print("\nAll Garment-Management assets generated!")
    print(f"Total files in assets: {len(os.listdir(ASSETS_DIR))}")

if __name__ == '__main__':
    main()