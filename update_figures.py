#!/usr/bin/env python3
"""
Create clean, professional figures for the flow forecasting literature review.
"""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

# Set better default parameters for publication-quality figures
plt.rcParams.update({
    'font.size': 12,
    'font.family': 'DejaVu Sans',
    'axes.linewidth': 1.5,
    'axes.labelsize': 14,
    'axes.titlesize': 16,
    'xtick.labelsize': 11,
    'ytick.labelsize': 11,
    'legend.fontsize': 11,
    'figure.titlesize': 18,
    'lines.linewidth': 2,
})

# ============================================================================
# FIGURE 1: Modeling Paradigms Classification
# ============================================================================

print("Creating Figure 1: Modeling Paradigms Classification...")

fig, ax = plt.subplots(figsize=(16, 10))

# Colors - professional palette
physical_color = '#3498db'  # Blue
data_color = '#27ae60'      # Green
hybrid_color = '#e67e22'    # Orange
unclassified_color = '#95a5a6'  # Gray

# Background
ax.set_xlim(0, 16)
ax.set_ylim(0, 11)
ax.axis('off')

# Title
ax.text(8, 10.5, 'Flow Forecasting Modeling Techniques',
        ha='center', va='top', fontsize=20, fontweight='bold')

ax.text(8, 10, 'Classification of 3,745 Publications from OpenAlex Database (1994-2026)',
        ha='center', va='top', fontsize=13, style='italic')

# Total Publications Banner
ax.add_patch(mpatches.Rectangle((6, 9.3), 4, 0.5, facecolor='#2c3e50', edgecolor='black', linewidth=2))
ax.text(8, 9.55, f'Total Publications: 3,745',
        ha='center', va='center', fontsize=14, fontweight='bold', color='white')

# Physical Models (Left)
rect1 = mpatches.FancyBboxPatch((0.8, 3.5), 4.5, 5.5, boxstyle="round,pad=0.1",
                                edgecolor='black', facecolor=physical_color, alpha=0.25, linewidth=2.5)
ax.add_patch(rect1)
ax.text(3.05, 8.8, 'PHYSICAL PROCESS-BASED', ha='center', fontweight='bold', fontsize=14)
ax.text(3.05, 8.4, '42 papers (1.1%)', ha='center', fontsize=13, color='#1a5276')
ax.text(3.05, 8.0, '━━━━━━━━━━━━━━━━━━', ha='center', fontsize=10)
ax.text(3.05, 7.5, 'Key Models:', ha='center', fontweight='bold', fontsize=12)
ax.text(3.05, 6.9, '• SHE/MIKE SHE', ha='center', fontsize=11)
ax.text(3.05, 6.4, '• VIC Model', ha='center', fontsize=11)
ax.text(3.05, 5.9, '• TOPMODEL', ha='center', fontsize=11)
ax.text(3.05, 5.4, '• HEC-HMS', ha='center', fontsize=11)
ax.text(3.05, 4.9, '• SWAT', ha='center', fontsize=11)
ax.text(3.05, 4.5, '━━━━━━━━━━━━━━━━━━', ha='center', fontsize=10)
ax.text(3.05, 4.0, 'Governing equations', ha='center', fontsize=10, style='italic')

# Data-Driven (Center)
rect2 = mpatches.FancyBboxPatch((5.8, 3.5), 4.5, 5.5, boxstyle="round,pad=0.1",
                                edgecolor='black', facecolor=data_color, alpha=0.25, linewidth=2.5)
ax.add_patch(rect2)
ax.text(8.05, 8.8, 'DATA-DRIVEN / ML', ha='center', fontweight='bold', fontsize=14)
ax.text(8.05, 8.4, '1,314 papers (35.1%)', ha='center', fontsize=13, color='#1e8449')
ax.text(8.05, 8.0, '━━━━━━━━━━━━━━━━━━', ha='center', fontsize=10)
ax.text(8.05, 7.5, 'Algorithms:', ha='center', fontweight='bold', fontsize=12)
ax.text(8.05, 6.9, '• ANN/MLP (1990s)', ha='center', fontsize=11)
ax.text(8.05, 6.4, '• SVM (2000s)', ha='center', fontsize=11)
ax.text(8.05, 5.9, '• LSTM/GRU (2015+)', ha='center', fontsize=11)
ax.text(8.05, 5.4, '• XGBoost', ha='center', fontsize=11)
ax.text(8.05, 4.9, '• CNN', ha='center', fontsize=11)
ax.text(8.05, 4.5, '━━━━━━━━━━━━━━━━━━', ha='center', fontsize=10)
ax.text(8.05, 4.0, 'Black-box learning', ha='center', fontsize=10, style='italic')

# Hybrid (Right)
rect3 = mpatches.FancyBboxPatch((10.8, 3.5), 4.5, 5.5, boxstyle="round,pad=0.1",
                                edgecolor='black', facecolor=hybrid_color, alpha=0.25, linewidth=2.5)
ax.add_patch(rect3)
ax.text(13.05, 8.8, 'HYBRID / ENSEMBLE', ha='center', fontweight='bold', fontsize=14)
ax.text(13.05, 8.4, '720 papers (19.2%)', ha='center', fontsize=13, color='#a04000')
ax.text(13.05, 8.0, '━━━━━━━━━━━━━━━━━━', ha='center', fontsize=10)
ax.text(13.05, 7.5, 'Methods:', ha='center', fontweight='bold', fontsize=12)
ax.text(13.05, 6.9, '• Wavelet-ML', ha='center', fontsize=11)
ax.text(13.05, 6.4, '• Physical-ML', ha='center', fontsize=11)
ax.text(13.05, 5.9, '• CNN-LSTM', ha='center', fontsize=11)
ax.text(13.05, 5.4, '• Decomposition', ha='center', fontsize=11)
ax.text(13.05, 4.9, '• Ensemble', ha='center', fontsize=11)
ax.text(13.05, 4.5, '━━━━━━━━━━━━━━━━━━', ha='center', fontsize=10)
ax.text(13.05, 4.0, 'Fastest Growing ↑', ha='center', fontsize=10, style='italic', fontweight='bold')

# Unclassified (Bottom)
rect4 = mpatches.FancyBboxPatch((3, 1.5), 10, 1.6, boxstyle="round,pad=0.1",
                                edgecolor='black', facecolor=unclassified_color, alpha=0.25, linewidth=2.5)
ax.add_patch(rect4)
ax.text(8, 2.8, 'UNCLASSIFIED / IMPLICIT', ha='center', fontweight='bold', fontsize=14)
ax.text(8, 2.3, '1,669 papers (44.6%) - Physical models used as benchmarks, multi-method studies',
        ha='center', fontsize=11)

# Evolution arrows
ax.annotate('', xy=(5.8, 6.25), xytext=(5.3, 6.25),
            arrowprops=dict(arrowstyle='->', lw=3, color='black'))
ax.annotate('', xy=(10.8, 6.25), xytext=(10.3, 6.25),
            arrowprops=dict(arrowstyle='->', lw=3, color='black'))

# Evolution label
ax.text(8, 3.3, '═════════════ Evolution of Modeling Paradigm ═════════════',
        ha='center', fontsize=11, style='italic')

# Add percentage labels at bottom
ax.text(3.05, 3.2, '1.1%', ha='center', fontsize=12, fontweight='bold', color=physical_color)
ax.text(8.05, 3.2, '35.1%', ha='center', fontsize=12, fontweight='bold', color=data_color)
ax.text(13.05, 3.2, '19.2%', ha='center', fontsize=12, fontweight='bold', color=hybrid_color)

plt.tight_layout()
plt.savefig('/mnt/d/openalex/figures/modeling_paradigms.png', dpi=300, bbox_inches='tight',
            facecolor='white', edgecolor='none')
print('✓ Figure 1 saved: figures/modeling_paradigms.png')

# ============================================================================
# FIGURE 2: Geographic Distribution
# ============================================================================

print("\nCreating Figure 2: Geographic Distribution...")

fig, ax = plt.subplots(figsize=(16, 10))

# Background
ax.set_xlim(0, 16)
ax.set_ylim(0, 11)
ax.axis('off')

# Title
ax.text(8, 10.5, 'Geographic Distribution of Flow Forecasting Research',
        ha='center', va='top', fontsize=20, fontweight='bold')

ax.text(8, 10, 'Analysis of 3,745 Publications from OpenAlex Database',
        ha='center', va='top', fontsize=13, style='italic')

# Research Production by Country (Top 10)
countries = ['China', 'USA', 'India', 'UK', 'Iran', 'Canada', 'Germany', 'Brazil', 'Turkey', 'Malaysia']
authorships = [3112, 1856, 750, 742, 659, 513, 356, 282, 268, 266]
colors_world = ['#e74c3c', '#3498db', '#27ae60', '#9b59b6', '#f39c12',
                '#1abc9c', '#34495e', '#e67e22', '#16a085', '#d35400']

# Horizontal bar chart
y_pos = np.arange(len(countries))
bars = ax.barh(y_pos, authorships, color=colors_world, alpha=0.8, edgecolor='black', linewidth=1.5)

# Add value labels
for i, (bar, val) in enumerate(zip(bars, authorships)):
    ax.text(val + 80, bar.get_y() + bar.get_height()/2,
            f'{val} ({val/94.22:.1f}%)',
            va='center', fontsize=10, fontweight='bold')

ax.set_yticks(y_pos)
ax.set_yticklabels(countries, fontsize=12)
ax.set_xlabel('Authorship Count', fontsize=14, fontweight='bold')
ax.invert_yaxis()
ax.set_xlim(0, 3500)
ax.set_ylim(len(countries), -1)

# Position the chart
ax.set_position([0.58, 0.32, 0.38, 0.60])  # [left, bottom, width, height]

# Scale Distribution (Left panel)
scale_colors = ['#8e44ad', '#2980b9', '#27ae60', '#95a5a6']
scales = ['Global/Continental', 'Regional (Basin)', 'Local (Station)', 'Unclassified']
counts = [86, 837, 69, 2753]

scale_y = 0.32
for i, (scale, count, color) in enumerate(zip(scales, counts, scale_colors)):
    y_pos = scale_y + i * 0.09

    # Bar
    bar_width = (count / 2753) * 4
    rect = mpatches.Rectangle((0.2, y_pos), bar_width, 0.07,
                             facecolor=color, edgecolor='black', linewidth=1.5, alpha=0.8)
    ax.add_patch(rect)

    # Label
    pct = count / 37.45
    ax.text(0.2, y_pos + 0.1, scale, fontsize=11, fontweight='bold')
    ax.text(0.2 + bar_width + 0.15, y_pos + 0.035,
            f'{count} ({pct:.1f}%)', fontsize=10, va='center')

# Scale section border
rect_scale = mpatches.FancyBboxPatch((0.1, 0.32), 4.2, 1.1, boxstyle='round,pad=0.05',
                                     edgecolor='#2980b9', facecolor='none', linewidth=2.5)
ax.add_patch(rect_scale)
ax.text(2.2, 1.46, 'SCALE DISTRIBUTION', ha='center', fontsize=12,
        fontweight='bold', color='#2980b9')

# Regional Study Areas (Middle Left)
regions_data = [
    ('China', 89, 'Yangtze, Yellow, Pearl Rivers'),
    ('USA', 69, 'Colorado, Mississippi, Western'),
    ('India', 52, 'Ganges, Godavari, Peninsular'),
    ('Middle East', 47, 'Turkey, Iran, Iraq (arid)'),
    ('Europe', 46, 'Danube, Rhine, Alpine'),
]

region_y = 0.32
for i, (region, count, focus) in enumerate(regions_data):
    y = region_y + i * 0.09
    ax.text(0.2, y + 0.04, f'• {region}:', fontsize=11, fontweight='bold')
    ax.text(0.75, y + 0.04, f'{count} papers', fontsize=10)
    ax.text(0.2, y - 0.02, focus, fontsize=9, style='italic', color='#555')

# Regional section border
rect_regional = mpatches.FancyBboxPatch((0.1, 1.45), 4.2, 1.45, boxstyle='round,pad=0.05',
                                       edgecolor='#27ae60', facecolor='none', linewidth=2.5)
ax.add_patch(rect_regional)
ax.text(2.2, 1.64, 'REGIONAL STUDY AREAS', ha='center', fontsize=12,
        fontweight='bold', color='#27ae60')

# Key Insights (Bottom Right)
insights = [
    'KEY INSIGHTS:',
    '',
    '• China leads (33.1% of output)',
    '• Asia dominates (50%+ combined)',
    '• Strong Western presence',
    '• 22.4% regional-scale focus',
    '• Only 2.3% global-scale studies',
]

insight_y = 2.2
for i, insight in enumerate(insights):
    y = insight_y - i * 0.09
    ax.text(11.5, y, insight, fontsize=10 if i > 0 else 11,
            fontweight='bold' if i == 0 else 'normal',
            ha='left')

# Insights box
rect_insights = mpatches.FancyBboxPatch((10.8, 2.15), 4.5, 1.3, boxstyle='round,pad=0.05',
                                        edgecolor='#e74c3c', facecolor='#fff5f5', linewidth=2)
ax.add_patch(rect_insights)

plt.tight_layout()
plt.savefig('/mnt/d/openalex/figures/geographic_distribution.png', dpi=300, bbox_inches='tight',
            facecolor='white', edgecolor='none')
print('✓ Figure 2 saved: figures/geographic_distribution.png')

# ============================================================================
# Summary
# ============================================================================

print("\n" + "="*60)
print("FIGURE GENERATION COMPLETE")
print("="*60)
print("\nFiles created:")
print("  • figures/modeling_paradigms.png")
print("  • figures/geographic_distribution.png")
print("\nSpecifications:")
print("  • Resolution: 300 DPI (publication quality)")
print("  • Format: PNG with white background")
print("  • Font size: 11-20pt (readable)")
print("  • Dimensions: 16×10 inches")
print("\nImprovements:")
print("  ✓ Larger, readable fonts (11-20pt)")
print("  ✓ Better spacing and layout")
print("  ✓ Professional color schemes")
print("  ✓ Clear labels and legends")
print("  ✓ Improved contrast")
print("  ✓ Publication-ready quality")
