"""Custom 3D Isometric SVG icons, academic portal banners, and Three.js 3D topology visualizer."""

from __future__ import annotations

import html
import itertools
from typing import Any

import streamlit as st
import streamlit.components.v1 as components

_SVG_COUNTER = itertools.count(1)


def clean_html(html_str: str) -> str:
    """Strip leading/trailing whitespace and empty lines so Markdown never treats HTML/SVG as code blocks."""
    return "\n".join(line.strip() for line in html_str.splitlines() if line.strip())


def get_portal_favicon() -> Any:
    """Generate a crisp 3D isometric cube favicon image with zero Unicode emojis."""
    try:
        from PIL import Image, ImageDraw

        img = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
        draw = ImageDraw.Draw(img)
        # Top face (Academic Gold highlight)
        draw.polygon([(32, 6), (56, 20), (32, 34), (8, 20)], fill=(217, 119, 6, 255))
        # Left face (Oxford Academic Navy)
        draw.polygon([(8, 20), (32, 34), (32, 58), (8, 44)], fill=(27, 54, 93, 255))
        # Right face (Deep Ink Navy)
        draw.polygon([(32, 34), (56, 20), (56, 44), (32, 58)], fill=(15, 35, 66, 255))
        # Specular isometric ridge lines
        draw.line([(8, 20), (32, 34), (56, 20)], fill=(254, 243, 199, 235), width=2)
        draw.line([(32, 34), (32, 58)], fill=(147, 197, 253, 210), width=2)
        return img
    except Exception:
        return None


# ---------------------------------------------------------------------------
# 1. Multi-Layered 3D Isometric SVG Icons (Zero Unicode Emojis)
# ---------------------------------------------------------------------------

def get_database_cylinder_svg(size: int = 52) -> str:
    """3D Stacked Relational Database Cylinder (Header & SQL Query Showcase)."""
    uid = next(_SVG_COUNTER)
    return clean_html(f"""<svg width="{size}" height="{size}" style="display:block;flex-shrink:0;" viewBox="0 0 64 64" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="3D Relational Database Icon">
  <defs>
    <filter id="db3d_sh_{uid}" x="-15%" y="-10%" width="130%" height="135%">
      <feDropShadow dx="0" dy="3" stdDeviation="2.4" flood-color="#0F172A" flood-opacity="0.18"/>
    </filter>
    <linearGradient id="db3d_top_{uid}" x1="14" y1="8" x2="50" y2="24" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#3B6CB7"/>
      <stop offset="55%" stop-color="#23487A"/>
      <stop offset="100%" stop-color="#1B365D"/>
    </linearGradient>
    <linearGradient id="db3d_wall_{uid}" x1="12" y1="20" x2="52" y2="20" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#10243F"/>
      <stop offset="32%" stop-color="#2B5288"/>
      <stop offset="70%" stop-color="#1B365D"/>
      <stop offset="100%" stop-color="#0C1B30"/>
    </linearGradient>
    <linearGradient id="db3d_gold_{uid}" x1="18" y1="14" x2="46" y2="52" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FBBF24"/>
      <stop offset="100%" stop-color="#B45309"/>
    </linearGradient>
  </defs>
  <ellipse cx="32" cy="57" rx="20" ry="4.5" fill="#0F172A" fill-opacity="0.12"/>
  <g filter="url(#db3d_sh_{uid})">
    <path d="M12 39.5V48.5C12 53.2 20.95 57 32 57C43.05 57 52 53.2 52 48.5V39.5C52 44.2 43.05 48 32 48C20.95 48 12 44.2 12 39.5Z" fill="url(#db3d_wall_{uid})"/>
    <ellipse cx="32" cy="39.5" rx="20" ry="7.5" fill="url(#db3d_top_{uid})" stroke="#60A5FA" stroke-opacity="0.45" stroke-width="0.9"/>
    <circle cx="44" cy="49.5" r="1.6" fill="url(#db3d_gold_{uid})"/>
    <path d="M12 27.5V36.5C12 41.2 20.95 45 32 45C43.05 45 52 41.2 52 36.5V27.5C52 32.2 43.05 36 32 36C20.95 36 12 32.2 12 27.5Z" fill="url(#db3d_wall_{uid})"/>
    <ellipse cx="32" cy="27.5" rx="20" ry="7.5" fill="url(#db3d_top_{uid})" stroke="#93C5FD" stroke-opacity="0.5" stroke-width="0.9"/>
    <circle cx="44" cy="37.5" r="1.6" fill="url(#db3d_gold_{uid})"/>
    <path d="M12 15.5V24.5C12 29.2 20.95 33 32 33C43.05 33 52 29.2 52 24.5V15.5C52 20.2 43.05 24 32 24C20.95 24 12 20.2 12 15.5Z" fill="url(#db3d_wall_{uid})"/>
    <ellipse cx="32" cy="15.5" rx="20" ry="7.5" fill="url(#db3d_top_{uid})" stroke="#DBEAFE" stroke-opacity="0.75" stroke-width="1.1"/>
    <ellipse cx="32" cy="15.2" rx="12.5" ry="4.3" fill="none" stroke="url(#db3d_gold_{uid})" stroke-width="1.2" stroke-opacity="0.9"/>
    <path d="M18 13.2C22 10.6 28.5 9.8 35 10.4" stroke="#FFFFFF" stroke-opacity="0.65" stroke-width="1.3" stroke-linecap="round"/>
    <circle cx="44" cy="25.5" r="1.6" fill="url(#db3d_gold_{uid})"/>
  </g>
</svg>""")


def get_neural_cube_svg(size: int = 48) -> str:
    """3D Neural Network Cube (Dashboard Overview)."""
    uid = next(_SVG_COUNTER)
    return clean_html(f"""<svg width="{size}" height="{size}" style="display:block;flex-shrink:0;" viewBox="0 0 64 64" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="3D Neural Network Cube Icon">
  <defs>
    <filter id="nc3d_sh_{uid}" x="-15%" y="-10%" width="130%" height="135%">
      <feDropShadow dx="0" dy="3" stdDeviation="2.4" flood-color="#0F172A" flood-opacity="0.18"/>
    </filter>
    <linearGradient id="nc3d_top_{uid}" x1="32" y1="8" x2="32" y2="30" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#60A5FA"/>
      <stop offset="100%" stop-color="#2563EB"/>
    </linearGradient>
    <linearGradient id="nc3d_left_{uid}" x1="10" y1="20" x2="32" y2="56" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#1E3A8A"/>
      <stop offset="100%" stop-color="#1B365D"/>
    </linearGradient>
    <linearGradient id="nc3d_right_{uid}" x1="32" y1="20" x2="54" y2="56" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#1B365D"/>
      <stop offset="100%" stop-color="#0F2342"/>
    </linearGradient>
    <linearGradient id="nc3d_core_{uid}" x1="22" y1="20" x2="42" y2="44" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FBBF24"/>
      <stop offset="100%" stop-color="#B45309"/>
    </linearGradient>
  </defs>
  <ellipse cx="32" cy="58" rx="19" ry="4" fill="#0F172A" fill-opacity="0.12"/>
  <g filter="url(#nc3d_sh_{uid})">
    <polygon points="32,8 54,20.5 32,33 10,20.5" fill="url(#nc3d_top_{uid})" fill-opacity="0.9"/>
    <polygon points="10,20.5 32,33 32,56 10,43.5" fill="url(#nc3d_left_{uid})" fill-opacity="0.94"/>
    <polygon points="32,33 54,20.5 54,43.5 32,56" fill="url(#nc3d_right_{uid})" fill-opacity="0.96"/>
    <polygon points="32,20 42,25.8 32,31.5 22,25.8" fill="#FDE68A"/>
    <polygon points="22,25.8 32,31.5 32,43 22,37.2" fill="url(#nc3d_core_{uid})"/>
    <polygon points="32,31.5 42,25.8 42,37.2 32,43" fill="#92400E"/>
    <polyline points="10,20.5 32,33 54,20.5" stroke="#DBEAFE" stroke-width="1.3" stroke-opacity="0.85"/>
    <line x1="32" y1="33" x2="32" y2="56" stroke="#93C5FD" stroke-width="1.2" stroke-opacity="0.75"/>
    <polygon points="32,8 54,20.5 54,43.5 32,56 10,43.5 10,20.5" stroke="#BAE6FD" stroke-width="1.1" fill="none"/>
    <circle cx="32" cy="8" r="2.4" fill="#F8FAFC" stroke="#1B365D" stroke-width="1"/>
    <circle cx="54" cy="20.5" r="2.4" fill="#F8FAFC" stroke="#1B365D" stroke-width="1"/>
    <circle cx="10" cy="20.5" r="2.4" fill="#F8FAFC" stroke="#1B365D" stroke-width="1"/>
    <circle cx="32" cy="33" r="2.6" fill="#FBBF24" stroke="#FFFFFF" stroke-width="1"/>
    <circle cx="32" cy="56" r="2.3" fill="#93C5FD" stroke="#1B365D" stroke-width="1"/>
  </g>
</svg>""")


def get_engineer_module_svg(size: int = 48) -> str:
    """3D Engineer & Architecture Module (Engineers & AI Models)."""
    uid = next(_SVG_COUNTER)
    return clean_html(f"""<svg width="{size}" height="{size}" style="display:block;flex-shrink:0;" viewBox="0 0 64 64" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="3D Engineer and Architecture Module Icon">
  <defs>
    <filter id="em3d_sh_{uid}" x="-15%" y="-10%" width="130%" height="135%">
      <feDropShadow dx="0" dy="3" stdDeviation="2.3" flood-color="#0F172A" flood-opacity="0.18"/>
    </filter>
    <linearGradient id="em3d_base_{uid}" x1="12" y1="26" x2="52" y2="44" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#476B9E"/>
      <stop offset="100%" stop-color="#1B365D"/>
    </linearGradient>
    <linearGradient id="em3d_chip_{uid}" x1="20" y1="12" x2="44" y2="28" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#FDE68A"/>
      <stop offset="55%" stop-color="#D97706"/>
      <stop offset="100%" stop-color="#B45309"/>
    </linearGradient>
  </defs>
  <ellipse cx="32" cy="57.5" rx="21" ry="4" fill="#0F172A" fill-opacity="0.12"/>
  <g filter="url(#em3d_sh_{uid})">
    <polygon points="32,24 56,37.5 32,51 8,37.5" fill="url(#em3d_base_{uid})"/>
    <polygon points="8,37.5 32,51 32,56.5 8,43" fill="#162C4E"/>
    <polygon points="32,51 56,37.5 56,43 32,56.5" fill="#0D1D35"/>
    <polyline points="8,37.5 32,51 56,37.5" stroke="#93C5FD" stroke-width="1" stroke-opacity="0.7"/>
    <line x1="18" y1="35" x2="24" y2="38.5" stroke="#FBBF24" stroke-width="1.5" stroke-linecap="round"/>
    <line x1="22" y1="32.5" x2="28" y2="36" stroke="#FBBF24" stroke-width="1.5" stroke-linecap="round"/>
    <line x1="46" y1="35" x2="40" y2="38.5" stroke="#FBBF24" stroke-width="1.5" stroke-linecap="round"/>
    <line x1="42" y1="32.5" x2="36" y2="36" stroke="#FBBF24" stroke-width="1.5" stroke-linecap="round"/>
    <polygon points="32,10 46,18 32,26 18,18" fill="url(#em3d_chip_{uid})"/>
    <polygon points="18,18 32,26 32,37 18,29" fill="#B45309"/>
    <polygon points="32,26 46,18 46,29 32,37" fill="#78350F"/>
    <polyline points="18,18 32,26 46,18" stroke="#FEF3C7" stroke-width="1.2"/>
    <polygon points="32,13.5 39.5,17.8 32,22 24.5,17.8" fill="#1B365D" stroke="#FEF3C7" stroke-width="0.9"/>
  </g>
</svg>""")


def get_dataset_blocks_svg(size: int = 48) -> str:
    """3D Layered Dataset Blocks (Datasets & Class Labels)."""
    uid = next(_SVG_COUNTER)
    return clean_html(f"""<svg width="{size}" height="{size}" style="display:block;flex-shrink:0;" viewBox="0 0 64 64" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="3D Layered Dataset Blocks Icon">
  <defs>
    <filter id="ds3d_sh_{uid}" x="-15%" y="-10%" width="130%" height="135%">
      <feDropShadow dx="0" dy="3" stdDeviation="2.3" flood-color="#0F172A" flood-opacity="0.18"/>
    </filter>
    <linearGradient id="ds3d_slab_{uid}" x1="10" y1="32" x2="54" y2="50" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#335C94"/>
      <stop offset="100%" stop-color="#1B365D"/>
    </linearGradient>
  </defs>
  <ellipse cx="32" cy="58" rx="21" ry="4" fill="#0F172A" fill-opacity="0.12"/>
  <g filter="url(#ds3d_sh_{uid})">
    <polygon points="32,29 56,42 32,55 8,42" fill="url(#ds3d_slab_{uid})"/>
    <polygon points="8,42 32,55 32,59 8,46" fill="#152C4E"/>
    <polygon points="32,55 56,42 56,46 32,59" fill="#0D1C33"/>
    <polygon points="32,8 43,14.2 32,20.4 21,14.2" fill="#60A5FA"/>
    <polygon points="21,14.2 32,20.4 32,31 21,24.8" fill="#2563EB"/>
    <polygon points="32,20.4 43,14.2 43,24.8 32,31" fill="#1E40AF"/>
    <polyline points="21,14.2 32,20.4 43,14.2" stroke="#EFF6FF" stroke-width="1"/>
    <polygon points="20,21 31,27.2 20,33.4 9,27.2" fill="#38BDF8"/>
    <polygon points="9,27.2 20,33.4 20,43.5 9,37.3" fill="#0284C7"/>
    <polygon points="20,33.4 31,27.2 31,37.3 20,43.5" fill="#0369A1"/>
    <polyline points="9,27.2 20,33.4 31,27.2" stroke="#E0F2FE" stroke-width="1"/>
    <polygon points="44,21 55,27.2 44,33.4 33,27.2" fill="#FCD34D"/>
    <polygon points="33,27.2 44,33.4 44,43.5 33,37.3" fill="#D97706"/>
    <polygon points="44,33.4 55,27.2 55,37.3 44,43.5" fill="#92400E"/>
    <polyline points="33,27.2 44,33.4 55,27.2" stroke="#FEF3C7" stroke-width="1"/>
  </g>
</svg>""")


def get_training_prism_svg(size: int = 48) -> str:
    """3D Model Training Pipeline Prism (Training Runs & Evaluations)."""
    uid = next(_SVG_COUNTER)
    return clean_html(f"""<svg width="{size}" height="{size}" style="display:block;flex-shrink:0;" viewBox="0 0 64 64" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="3D Training Pipeline Prism Icon">
  <defs>
    <filter id="tp3d_sh_{uid}" x="-15%" y="-10%" width="130%" height="135%">
      <feDropShadow dx="0" dy="3" stdDeviation="2.3" flood-color="#0F172A" flood-opacity="0.18"/>
    </filter>
  </defs>
  <ellipse cx="32" cy="58" rx="22" ry="4" fill="#0F172A" fill-opacity="0.12"/>
  <g filter="url(#tp3d_sh_{uid})">
    <polygon points="16,31 25,36 16,41 7,36" fill="#93C5FD"/>
    <polygon points="7,36 16,41 16,53 7,48" fill="#2563EB"/>
    <polygon points="16,41 25,36 25,48 16,53" fill="#1E3A8A"/>
    <polyline points="7,36 16,41 25,36" stroke="#EFF6FF" stroke-width="0.9"/>
    <polygon points="32,20 41,25 32,30 23,25" fill="#60A5FA"/>
    <polygon points="23,25 32,30 32,53 23,48" fill="#1B365D"/>
    <polygon points="32,30 41,25 41,48 32,53" fill="#0F2342"/>
    <polyline points="23,25 32,30 41,25" stroke="#DBEAFE" stroke-width="1"/>
    <polygon points="48,9 57,14 48,19 39,14" fill="#FDE68A"/>
    <polygon points="39,14 48,19 48,53 39,48" fill="#D97706"/>
    <polygon points="48,19 57,14 57,48 48,53" fill="#92400E"/>
    <polyline points="39,14 48,19 57,14" stroke="#FFFBEB" stroke-width="1.1"/>
    <path d="M16 35 L32 24 L48 13" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round" stroke-dasharray="2 2"/>
    <circle cx="16" cy="35" r="2.2" fill="#FFFFFF" stroke="#1B365D" stroke-width="1"/>
    <circle cx="32" cy="24" r="2.2" fill="#FFFFFF" stroke="#1B365D" stroke-width="1"/>
    <circle cx="48" cy="13" r="2.6" fill="#10B981" stroke="#FFFFFF" stroke-width="1.2"/>
  </g>
</svg>""")


ICON_BUILDERS = {
    "database": get_database_cylinder_svg,
    "dashboard": get_neural_cube_svg,
    "engineers": get_engineer_module_svg,
    "datasets": get_dataset_blocks_svg,
    "training": get_training_prism_svg,
}


def get_icon_svg(icon_key: str, size: int = 48) -> str:
    """Return the requested 3D isometric SVG markup by key."""
    builder = ICON_BUILDERS.get(icon_key, get_database_cylinder_svg)
    return clean_html(builder(size=size))


# ---------------------------------------------------------------------------
# 2. Academic Portal CSS & Banner Renderers
# ---------------------------------------------------------------------------

def inject_academic_css() -> None:
    """Inject Academic University Research Portal CSS styling into Streamlit."""
    css_block = clean_html(
        """
        <style>
        .block-container {
            padding-top: 1.5rem !important;
            padding-bottom: 2.5rem !important;
            max-width: 1380px !important;
        }
        h1, h2, h3, h4 {
            color: #0F172A !important;
            letter-spacing: -0.015em;
        }
        .academic-top-banner {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 14px;
            background: linear-gradient(135deg, #FFFFFF 0%, #F1F5F9 100%);
            border: 1px solid #CBD5E1;
            border-top: 4px solid #1B365D;
            border-bottom: 2px solid #B45309;
            border-radius: 12px;
            padding: 1.1rem 1.5rem;
            margin-bottom: 1.35rem;
            box-shadow: 0 4px 14px rgba(15, 23, 42, 0.06);
        }
        .academic-banner-left {
            display: flex;
            align-items: center;
            gap: 14px;
        }
        .academic-banner-icon {
            flex-shrink: 0;
            display: flex;
            align-items: center;
            justify-content: center;
            background: #EEF2F6;
            border: 1px solid #CBD5E1;
            border-radius: 10px;
            padding: 0.45rem;
        }
        .academic-eyebrow {
            font-size: 0.73rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.09em;
            color: #B45309;
            margin-bottom: 0.18rem;
        }
        .academic-main-title {
            font-size: 1.4rem;
            font-weight: 800;
            color: #1B365D;
            margin: 0;
            line-height: 1.22;
        }
        .academic-subtitle {
            font-size: 0.88rem;
            color: #475569;
            margin: 0.22rem 0 0 0;
            font-weight: 500;
        }
        .mysql-status-badge {
            display: inline-flex;
            align-items: center;
            gap: 0.55rem;
            background: #FFFFFF;
            border: 1px solid #CBD5E1;
            border-radius: 999px;
            padding: 0.42rem 0.9rem;
            font-size: 0.8rem;
            font-weight: 600;
            color: #1E293B;
            white-space: nowrap;
            box-shadow: 0 1px 3px rgba(15, 23, 42, 0.05);
        }
        .mysql-status-dot {
            width: 9px;
            height: 9px;
            border-radius: 50%;
            background-color: #10B981;
            box-shadow: 0 0 0 3px rgba(16, 185, 129, 0.22), 0 0 8px rgba(16, 185, 129, 0.65);
            animation: statusPulse 2.4s ease-in-out infinite;
        }
        @keyframes statusPulse {
            0%, 100% { box-shadow: 0 0 0 3px rgba(16, 185, 129, 0.20), 0 0 7px rgba(16, 185, 129, 0.55); }
            50% { box-shadow: 0 0 0 5px rgba(16, 185, 129, 0.30), 0 0 12px rgba(16, 185, 129, 0.85); }
        }
        .page-title-banner {
            display: flex;
            align-items: center;
            gap: 14px;
            background: #FFFFFF;
            border: 1px solid #CBD5E1;
            border-left: 4px solid #1B365D;
            border-radius: 10px;
            padding: 0.9rem 1.25rem;
            margin-bottom: 1.15rem;
            box-shadow: 0 2px 6px rgba(15, 23, 42, 0.04);
        }
        .page-title-banner h2 {
            margin: 0 !important;
            padding: 0 !important;
            font-size: 1.28rem !important;
            font-weight: 700 !important;
            color: #1B365D !important;
        }
        .page-title-banner p {
            margin: 0.2rem 0 0 0 !important;
            font-size: 0.87rem !important;
            color: #475569 !important;
        }
        .iso-section-header {
            display: flex;
            align-items: center;
            gap: 14px;
            margin: 0.9rem 0 0.6rem 0;
            padding-bottom: 0.35rem;
            border-bottom: 1px solid #E2E8F0;
        }
        .iso-section-header h3 {
            margin: 0 !important;
            padding: 0 !important;
            font-size: 1.06rem !important;
            font-weight: 700 !important;
            color: #1B365D !important;
        }
        .sidebar-portal-brand {
            display: flex;
            align-items: center;
            gap: 14px;
            background: #FFFFFF;
            border: 1px solid #CBD5E1;
            border-top: 3px solid #B45309;
            border-radius: 10px;
            padding: 0.75rem 0.85rem;
            margin-bottom: 0.9rem;
            box-shadow: 0 1px 4px rgba(15, 23, 42, 0.05);
        }
        .sidebar-brand-title {
            font-size: 0.94rem;
            font-weight: 800;
            color: #1B365D;
            line-height: 1.2;
        }
        .sidebar-brand-sub {
            font-size: 0.74rem;
            color: #64748B;
            margin-top: 0.12rem;
            font-family: monospace;
        }
        [data-testid="stMetric"] {
            background-color: #FFFFFF !important;
            border: 1px solid #CBD5E1 !important;
            border-top: 3px solid #1B365D !important;
            border-radius: 10px !important;
            padding: 0.95rem 1.1rem !important;
            box-shadow: 0 2px 8px rgba(15, 23, 42, 0.05) !important;
        }
        [data-testid="stMetricLabel"] {
            font-weight: 600 !important;
            color: #475569 !important;
            text-transform: uppercase;
            letter-spacing: 0.04em;
            font-size: 0.76rem !important;
        }
        [data-testid="stMetricValue"] {
            color: #1B365D !important;
            font-weight: 800 !important;
        }
        [data-testid="stForm"] {
            background-color: #FFFFFF !important;
            border: 1px solid #CBD5E1 !important;
            border-radius: 10px !important;
            padding: 1.15rem !important;
            box-shadow: 0 2px 6px rgba(15, 23, 42, 0.04) !important;
        }
        [data-testid="stDataFrame"] {
            border: 1px solid #CBD5E1 !important;
            border-radius: 8px !important;
            background-color: #FFFFFF !important;
            box-shadow: 0 1px 4px rgba(15, 23, 42, 0.04) !important;
            overflow: hidden;
        }
        .stButton > button,
        .stFormSubmitButton > button {
            border-radius: 8px !important;
            font-weight: 600 !important;
            letter-spacing: 0.01em;
            transition: all 0.18s ease !important;
        }
        .stButton > button[kind="primary"],
        .stFormSubmitButton > button[kind="primary"] {
            background-color: #1B365D !important;
            border-color: #1B365D !important;
            color: #FFFFFF !important;
        }
        .stButton > button[kind="primary"]:hover,
        .stFormSubmitButton > button[kind="primary"]:hover {
            background-color: #132847 !important;
            border-color: #B45309 !important;
            box-shadow: 0 3px 8px rgba(27, 54, 93, 0.22) !important;
        }
        [data-testid="stSidebar"] {
            border-right: 1px solid #CBD5E1 !important;
        }
        @media (max-width: 768px) {
            .academic-top-banner {
                flex-direction: column;
                align-items: flex-start;
            }
        }
        </style>
        """
    )
    st.markdown(css_block, unsafe_allow_html=True)


def get_institutional_header_html() -> str:
    """Build minified HTML for the institutional top banner."""
    db_svg = get_database_cylinder_svg(size=50)
    return clean_html(
        f"""
        <div class="academic-top-banner">
            <div class="academic-banner-left" style="display:flex;align-items:center;gap:14px;">
                <div class="academic-banner-icon">
                    {db_svg}
                </div>
                <div>
                    <div class="academic-eyebrow">University Research Portal &middot; Third Normal Form Schema</div>
                    <h1 class="academic-main-title">AI Dataset &amp; Model Training Management System</h1>
                    <p class="academic-subtitle">Department of Artificial Intelligence &amp; Robotics Engineering &mdash; Relational DBMS Implementation</p>
                </div>
            </div>
            <div class="mysql-status-badge" title="Active InnoDB Connection">
                <span class="mysql-status-dot"></span>
                <span>MySQL 8.0 Connected</span>
            </div>
        </div>
        """
    )


def render_institutional_header() -> None:
    """Render the institutional top banner with 3D database cylinder and status badge."""
    st.markdown(clean_html(get_institutional_header_html()), unsafe_allow_html=True)


def get_sidebar_brand_html() -> str:
    """Build minified HTML for the sidebar database badge."""
    db_svg = get_database_cylinder_svg(size=38)
    return clean_html(
        f"""
        <div class="sidebar-portal-brand" style="display:flex;align-items:center;gap:14px;">
            <div style="display:flex;align-items:center;flex-shrink:0;">
                {db_svg}
            </div>
            <div>
                <div class="sidebar-brand-title">AI Tracker Portal</div>
                <div class="sidebar-brand-sub">Schema: ai_tracker_db</div>
            </div>
        </div>
        """
    )


def render_sidebar_brand() -> None:
    """Render the sidebar portal emblem with a 3D database cylinder icon."""
    st.sidebar.markdown(clean_html(get_sidebar_brand_html()), unsafe_allow_html=True)


def get_page_banner_html(icon_key: str, title: str, subtitle: str) -> str:
    """Build minified HTML for a page header banner with 3D isometric SVG icon."""
    svg = get_icon_svg(icon_key, size=46)
    safe_title = html.escape(title)
    safe_sub = html.escape(subtitle)
    return clean_html(
        f"""
        <div class="page-title-banner" style="display:flex;align-items:center;gap:14px;">
            <div style="flex-shrink:0;display:flex;align-items:center;">
                {svg}
            </div>
            <div>
                <h2>{safe_title}</h2>
                <p>{safe_sub}</p>
            </div>
        </div>
        """
    )


def render_page_banner(icon_key: str, title: str, subtitle: str) -> None:
    """Render a custom HTML page header card with a 3D isometric SVG icon."""
    st.markdown(
        clean_html(get_page_banner_html(icon_key, title, subtitle)),
        unsafe_allow_html=True,
    )


def get_section_header_html(icon_key: str, title: str) -> str:
    """Build minified HTML for a section heading paired with a 3D isometric SVG icon."""
    svg = get_icon_svg(icon_key, size=28)
    safe_title = html.escape(title)
    return clean_html(
        f"""
        <div class="iso-section-header" style="display:flex;align-items:center;gap:14px;">
            <span style="display:inline-flex;align-items:center;flex-shrink:0;">
                {svg}
            </span>
            <h3>{safe_title}</h3>
        </div>
        """
    )


def render_section_header(icon_key: str, title: str) -> None:
    """Render a section heading paired with a 3D isometric SVG icon."""
    st.markdown(
        clean_html(get_section_header_html(icon_key, title)),
        unsafe_allow_html=True,
    )


# ---------------------------------------------------------------------------
# 3. Interactive Three.js 3D System Topology Visualizer (Page 1)
# ---------------------------------------------------------------------------

def render_3d_system_topology(
    datasets_count: int, models_count: int, runs_count: int
) -> None:
    """Render an interactive 3D Neural & Relational Architecture topology using Three.js."""
    ds_total = max(0, int(datasets_count))
    md_total = max(0, int(models_count))
    rn_total = max(0, int(runs_count))

    ds_nodes = max(1, min(ds_total, 16)) if ds_total > 0 else 0
    md_nodes = max(1, min(md_total, 16)) if md_total > 0 else 0
    rn_nodes = max(1, min(rn_total, 22)) if rn_total > 0 else 0

    topology_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<style>
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{
    width: 100%;
    height: 240px;
    overflow: hidden;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    background: transparent;
  }}
  .topo-card {{
    position: relative;
    width: 100%;
    height: 236px;
    background: linear-gradient(180deg, #EEF2F6 0%, #E2E8F0 100%);
    border: 1px solid #CBD5E1;
    border-top: 3px solid #1B365D;
    border-radius: 10px;
    overflow: hidden;
    box-shadow: 0 2px 8px rgba(15, 23, 42, 0.05);
  }}
  #topo-canvas {{
    width: 100%;
    height: 100%;
    display: block;
    cursor: grab;
  }}
  #topo-canvas:active {{
    cursor: grabbing;
  }}
  .topo-overlay-top {{
    position: absolute;
    top: 10px;
    left: 14px;
    right: 14px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    pointer-events: none;
    z-index: 2;
  }}
  .topo-title {{
    font-size: 11.5px;
    font-weight: 700;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    color: #1B365D;
    background: rgba(255, 255, 255, 0.88);
    border: 1px solid #CBD5E1;
    padding: 4px 10px;
    border-radius: 6px;
  }}
  .topo-hint {{
    font-size: 11px;
    font-weight: 500;
    color: #475569;
    background: rgba(255, 255, 255, 0.84);
    border: 1px solid #CBD5E1;
    padding: 3px 9px;
    border-radius: 999px;
  }}
  .topo-legend {{
    position: absolute;
    bottom: 9px;
    left: 14px;
    display: flex;
    flex-wrap: wrap;
    gap: 10px;
    pointer-events: none;
    z-index: 2;
    background: rgba(255, 255, 255, 0.88);
    border: 1px solid #CBD5E1;
    padding: 4px 10px;
    border-radius: 6px;
    font-size: 11px;
    color: #0F172A;
    font-weight: 600;
  }}
  .leg-item {{
    display: inline-flex;
    align-items: center;
    gap: 5px;
  }}
  .swatch {{
    width: 9px;
    height: 9px;
    display: inline-block;
    border-radius: 2px;
  }}
  .swatch-core {{ background: linear-gradient(135deg, #1B365D, #D97706); border-radius: 50%; }}
  .swatch-ds {{ background: #2563EB; }}
  .swatch-md {{ background: #D97706; transform: rotate(45deg); width: 8px; height: 8px; }}
  .swatch-rn {{ background: #0EA5E9; border-radius: 50%; }}
  #fallback-msg {{
    display: none;
    position: absolute;
    inset: 0;
    align-items: center;
    justify-content: center;
    color: #475569;
    font-size: 13px;
    font-weight: 600;
  }}
</style>
</head>
<body>
  <div class="topo-card" id="topo-container">
    <div class="topo-overlay-top">
      <div class="topo-title">3D Relational &amp; Neural System Topology</div>
      <div class="topo-hint">Drag to Rotate &middot; Scroll to Zoom</div>
    </div>
    <canvas id="topo-canvas"></canvas>
    <div id="fallback-msg">Interactive 3D WebGL view requires Three.js CDN access.</div>
    <div class="topo-legend">
      <span class="leg-item"><span class="swatch swatch-core"></span>MySQL 8.0 Core</span>
      <span class="leg-item"><span class="swatch swatch-ds"></span>Datasets ({ds_total} Cubes)</span>
      <span class="leg-item"><span class="swatch swatch-md"></span>AI Models ({md_total} Octahedrons)</span>
      <span class="leg-item"><span class="swatch swatch-rn"></span>Training Runs ({rn_total} Spheres)</span>
    </div>
  </div>

  <script src="https://cdn.jsdelivr.net/npm/three@0.128.0/build/three.min.js"></script>
  <script>
    (function () {{
      const container = document.getElementById("topo-container");
      const canvas = document.getElementById("topo-canvas");
      const fallback = document.getElementById("fallback-msg");

      if (typeof THREE === "undefined") {{
        fallback.style.display = "flex";
        return;
      }}

      const scene = new THREE.Scene();
      const width = container.clientWidth || 900;
      const height = container.clientHeight || 236;

      const camera = new THREE.PerspectiveCamera(40, width / height, 0.1, 100);
      const renderer = new THREE.WebGLRenderer({{
        canvas: canvas,
        antialias: true,
        alpha: true
      }});
      renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
      renderer.setSize(width, height);

      const ambientLight = new THREE.AmbientLight(0xffffff, 0.78);
      scene.add(ambientLight);

      const keyLight = new THREE.DirectionalLight(0xffffff, 0.95);
      keyLight.position.set(6, 9, 7);
      scene.add(keyLight);

      const goldRimLight = new THREE.PointLight(0xf59e0b, 0.85, 25);
      goldRimLight.position.set(-5, -3, 5);
      scene.add(goldRimLight);

      const blueRimLight = new THREE.PointLight(0x38bdf8, 0.9, 25);
      blueRimLight.position.set(4, 5, -6);
      scene.add(blueRimLight);

      const worldGroup = new THREE.Group();
      scene.add(worldGroup);

      // Central 3D Metallic Navy & Gold Core (MySQL Relational Engine)
      const coreGroup = new THREE.Group();
      worldGroup.add(coreGroup);

      const navyCoreMat = new THREE.MeshStandardMaterial({{
        color: 0x1b365d,
        metalness: 0.72,
        roughness: 0.24
      }});
      const coreMesh = new THREE.Mesh(new THREE.IcosahedronGeometry(0.88, 1), navyCoreMat);
      coreGroup.add(coreMesh);

      const wireMat = new THREE.MeshBasicMaterial({{
        color: 0x93c5fd,
        wireframe: true,
        transparent: true,
        opacity: 0.35
      }});
      const coreWire = new THREE.Mesh(new THREE.IcosahedronGeometry(0.93, 1), wireMat);
      coreGroup.add(coreWire);

      const goldMat = new THREE.MeshStandardMaterial({{
        color: 0xd97706,
        metalness: 0.82,
        roughness: 0.2,
        emissive: 0x78350f,
        emissiveIntensity: 0.2
      }});
      const ring1 = new THREE.Mesh(new THREE.TorusGeometry(1.26, 0.045, 16, 64), goldMat);
      ring1.rotation.x = Math.PI / 2.6;
      coreGroup.add(ring1);

      const ring2 = new THREE.Mesh(new THREE.TorusGeometry(1.42, 0.032, 16, 64), goldMat);
      ring2.rotation.y = Math.PI / 3.2;
      ring2.rotation.x = -Math.PI / 4.0;
      coreGroup.add(ring2);

      // Orbiting 3D Geometric Nodes
      const dsCount = {ds_nodes};
      const mdCount = {md_nodes};
      const rnCount = {rn_nodes};

      const datasetNodes = [];
      const modelNodes = [];
      const runNodes = [];

      const cubeGeo = new THREE.BoxGeometry(0.34, 0.34, 0.34);
      const cubeMat = new THREE.MeshStandardMaterial({{
        color: 0x2563eb,
        metalness: 0.45,
        roughness: 0.28
      }});

      for (let i = 0; i < dsCount; i++) {{
        const mesh = new THREE.Mesh(cubeGeo, cubeMat);
        const angle = (i / Math.max(dsCount, 1)) * Math.PI * 2;
        datasetNodes.push({{
          mesh: mesh,
          baseAngle: angle,
          radius: 2.35,
          speed: 0.36,
          yAmp: 0.32,
          phase: i * 0.9
        }});
        worldGroup.add(mesh);
      }}

      const octGeo = new THREE.OctahedronGeometry(0.27, 0);
      const octMat = new THREE.MeshStandardMaterial({{
        color: 0xd97706,
        metalness: 0.58,
        roughness: 0.25
      }});

      for (let i = 0; i < mdCount; i++) {{
        const mesh = new THREE.Mesh(octGeo, octMat);
        const angle = (i / Math.max(mdCount, 1)) * Math.PI * 2 + 0.4;
        modelNodes.push({{
          mesh: mesh,
          baseAngle: angle,
          radius: 3.25,
          speed: -0.26,
          yAmp: 0.52,
          phase: i * 1.15
        }});
        worldGroup.add(mesh);
      }}

      const sphGeo = new THREE.SphereGeometry(0.19, 18, 18);
      const sphMat = new THREE.MeshStandardMaterial({{
        color: 0x0ea5e9,
        metalness: 0.35,
        roughness: 0.22,
        emissive: 0x0284c7,
        emissiveIntensity: 0.22
      }});

      for (let i = 0; i < rnCount; i++) {{
        const mesh = new THREE.Mesh(sphGeo, sphMat);
        const angle = (i / Math.max(rnCount, 1)) * Math.PI * 2 + 0.8;
        runNodes.push({{
          mesh: mesh,
          baseAngle: angle,
          radius: 4.15,
          speed: 0.2,
          yAmp: 0.68,
          phase: i * 0.75
        }});
        worldGroup.add(mesh);
      }}

      // Glowing Light-Blue Relational Edges
      const totalEdges = dsCount + mdCount + rnCount * 2;
      const linePositions = new Float32Array(Math.max(totalEdges, 1) * 6);
      const lineGeo = new THREE.BufferGeometry();
      lineGeo.setAttribute("position", new THREE.BufferAttribute(linePositions, 3));

      const lineMat = new THREE.LineBasicMaterial({{
        color: 0x38bdf8,
        transparent: true,
        opacity: 0.5
      }});
      const relationalLines = new THREE.LineSegments(lineGeo, lineMat);
      worldGroup.add(relationalLines);

      // Smooth Auto-Rotation + Drag Orbit + Wheel Zoom
      let isDragging = false;
      let prevX = 0;
      let prevY = 0;
      let targetTheta = 0.45;
      let targetPhi = 1.18;
      let currentTheta = targetTheta;
      let currentPhi = targetPhi;
      let radius = 7.4;
      let targetRadius = 7.4;

      canvas.addEventListener("pointerdown", function (e) {{
        isDragging = true;
        prevX = e.clientX;
        prevY = e.clientY;
      }});

      window.addEventListener("pointerup", function () {{
        isDragging = false;
      }});

      window.addEventListener("pointermove", function (e) {{
        if (!isDragging) return;
        const dx = e.clientX - prevX;
        const dy = e.clientY - prevY;
        prevX = e.clientX;
        prevY = e.clientY;
        targetTheta -= dx * 0.008;
        targetPhi = Math.max(0.45, Math.min(2.45, targetPhi - dy * 0.008));
      }});

      canvas.addEventListener("wheel", function (e) {{
        e.preventDefault();
        targetRadius = Math.max(4.6, Math.min(11.5, targetRadius + e.deltaY * 0.004));
      }}, {{ passive: false }});

      window.addEventListener("resize", function () {{
        const w = container.clientWidth || 900;
        const h = container.clientHeight || 236;
        camera.aspect = w / h;
        camera.updateProjectionMatrix();
        renderer.setSize(w, h);
      }});

      const clock = new THREE.Clock();

      function animate() {{
        requestAnimationFrame(animate);
        const t = clock.getElapsedTime();

        if (!isDragging) {{
          targetTheta += 0.0032;
        }}

        currentTheta += (targetTheta - currentTheta) * 0.08;
        currentPhi += (targetPhi - currentPhi) * 0.08;
        radius += (targetRadius - radius) * 0.08;

        camera.position.x = radius * Math.sin(currentPhi) * Math.sin(currentTheta);
        camera.position.y = radius * Math.cos(currentPhi);
        camera.position.z = radius * Math.sin(currentPhi) * Math.cos(currentTheta);
        camera.lookAt(0, 0, 0);

        coreMesh.rotation.y = t * 0.35;
        coreMesh.rotation.x = t * 0.18;
        coreWire.rotation.y = -t * 0.25;
        ring1.rotation.z = t * 0.45;
        ring2.rotation.z = -t * 0.38;

        let ptr = 0;

        for (let i = 0; i < datasetNodes.length; i++) {{
          const n = datasetNodes[i];
          const a = n.baseAngle + t * n.speed;
          n.mesh.position.set(
            Math.cos(a) * n.radius,
            Math.sin(t * 0.9 + n.phase) * n.yAmp,
            Math.sin(a) * n.radius * 0.72
          );
          n.mesh.rotation.x = t * 0.8 + i;
          n.mesh.rotation.y = t * 0.6 + i;

          linePositions[ptr++] = 0;
          linePositions[ptr++] = 0;
          linePositions[ptr++] = 0;
          linePositions[ptr++] = n.mesh.position.x;
          linePositions[ptr++] = n.mesh.position.y;
          linePositions[ptr++] = n.mesh.position.z;
        }}

        for (let i = 0; i < modelNodes.length; i++) {{
          const n = modelNodes[i];
          const a = n.baseAngle + t * n.speed;
          n.mesh.position.set(
            Math.cos(a) * n.radius,
            Math.cos(t * 0.75 + n.phase) * n.yAmp,
            Math.sin(a) * n.radius * 0.78
          );
          n.mesh.rotation.y = -t * 0.9 + i;
          n.mesh.rotation.z = t * 0.5;

          linePositions[ptr++] = 0;
          linePositions[ptr++] = 0;
          linePositions[ptr++] = 0;
          linePositions[ptr++] = n.mesh.position.x;
          linePositions[ptr++] = n.mesh.position.y;
          linePositions[ptr++] = n.mesh.position.z;
        }}

        for (let i = 0; i < runNodes.length; i++) {{
          const n = runNodes[i];
          const a = n.baseAngle + t * n.speed;
          n.mesh.position.set(
            Math.cos(a) * n.radius,
            Math.sin(t * 0.65 + n.phase) * n.yAmp,
            Math.sin(a) * n.radius * 0.82
          );

          if (datasetNodes.length > 0) {{
            const dsRef = datasetNodes[i % datasetNodes.length].mesh.position;
            linePositions[ptr++] = dsRef.x;
            linePositions[ptr++] = dsRef.y;
            linePositions[ptr++] = dsRef.z;
            linePositions[ptr++] = n.mesh.position.x;
            linePositions[ptr++] = n.mesh.position.y;
            linePositions[ptr++] = n.mesh.position.z;
          }}

          if (modelNodes.length > 0) {{
            const mdRef = modelNodes[i % modelNodes.length].mesh.position;
            linePositions[ptr++] = mdRef.x;
            linePositions[ptr++] = mdRef.y;
            linePositions[ptr++] = mdRef.z;
            linePositions[ptr++] = n.mesh.position.x;
            linePositions[ptr++] = n.mesh.position.y;
            linePositions[ptr++] = n.mesh.position.z;
          }}
        }}

        lineGeo.attributes.position.needsUpdate = true;
        renderer.render(scene, camera);
      }}

      animate();
    }})();
  </script>
</body>
</html>"""

    if hasattr(st, "iframe"):
        st.iframe(topology_html, height=240)
    else:
        components.html(topology_html, height=240, scrolling=False)
