"""The Healthcare Intelligence System logo, as SVG, so it stays sharp at any size.

The mark is a green rounded square with a white heart and a pulse line running
through it: the heart for care, the line for a reading. PNG copies for the
browser tab and the sidebar are in assets/ (favicon.png, logo.png, logo_wide.png).
"""

GREEN = "#2F7D6D"


def mark(size=46, color=GREEN):
    """The square logo mark as inline SVG."""
    return f"""<svg width="{size}" height="{size}" viewBox="0 0 64 64" role="img"
  aria-label="Healthcare Intelligence System logo" xmlns="http://www.w3.org/2000/svg">
  <rect width="64" height="64" rx="15" fill="{color}"/>
  <path d="M32 51C19 42.5 11 35 11 25.5 11 18.5 16.4 13 23 13c3.9 0 7 1.9 9 5
           2-3.1 5.1-5 9-5 6.6 0 12 5.5 12 12.5C53 35 45 42.5 32 51z" fill="#fff"/>
  <path d="M13 31h10.5l3-6.5 4.5 13 4.5-17 3.5 10.5H51" fill="none" stroke="{color}"
        stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>
</svg>"""
