#!/usr/bin/env python3
"""
Generate flow forecasting modeling paradigms diagram.
"""
import os
import sys

sys.path.insert(0, '/home/umair/.claude/skills/scientific-schematics')

try:
    from scripts.generate_schematic_ai import ScientificSchematicGenerator
except ImportError:
    print("Error: Cannot import generate_schematic_ai")
    print("Creating a simple matplotlib diagram instead...")

    import matplotlib.pyplot as plt
    import matplotlib.patches as mpatches

    # Create figure
    fig, ax = plt.subplots(figsize=(14, 8))

    # Colors
    physical_color = '#3498db'  # Blue
    data_color = '#27ae60'      # Green
    hybrid_color = '#e67e22'    # Orange
    unclassified_color = '#95a5a6'  # Gray

    # Background
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 10)
    ax.axis('off')

    # Title
    ax.text(7, 9.5, 'Flow Forecasting Modeling Techniques Classification',
            ha='center', va='top', fontsize=16, fontweight='bold')

    ax.text(7, 9, 'Total Publications: 3,745 from OpenAlex Database (1994-2026)',
            ha='center', va='top', fontsize=11, style='italic')

    # Physical Models (Left)
    rect1 = mpatches.FancyBboxPatch((0.5, 2.5), 4, 5.5, boxstyle="round,pad=0.1",
                                    edgecolor='black', facecolor=physical_color, alpha=0.3, linewidth=2)
    ax.add_patch(rect1)
    ax.text(2.5, 7.8, 'PHYSICAL PROCESS-BASED', ha='center', fontweight='bold', fontsize=11)
    ax.text(2.5, 7.3, '42 papers (1.1%)', ha='center', fontsize=10)
    ax.text(2.5, 6.8, '━'*25, ha='center')
    ax.text(2.5, 6.3, 'Models:', ha='center', fontweight='bold', fontsize=9)
    ax.text(2.5, 5.8, '• SHE/MIKE SHE', ha='center', fontsize=9)
    ax.text(2.5, 5.3, '• VIC Model', ha='center', fontsize=9)
    ax.text(2.5, 4.8, '• TOPMODEL', ha='center', fontsize=9)
    ax.text(2.5, 4.3, '• HEC-HMS', ha='center', fontsize=9)
    ax.text(2.5, 3.8, '• SWAT', ha='center', fontsize=9)
    ax.text(2.5, 3.3, '━'*25, ha='center')
    ax.text(2.5, 2.8, 'Governing equations', ha='center', fontsize=8, style='italic')

    # Data-Driven (Center)
    rect2 = mpatches.FancyBboxPatch((5, 2.5), 4, 5.5, boxstyle="round,pad=0.1",
                                    edgecolor='black', facecolor=data_color, alpha=0.3, linewidth=2)
    ax.add_patch(rect2)
    ax.text(7, 7.8, 'DATA-DRIVEN / ML', ha='center', fontweight='bold', fontsize=11)
    ax.text(7, 7.3, '1,314 papers (35.1%)', ha='center', fontsize=10)
    ax.text(7, 6.8, '━'*25, ha='center')
    ax.text(7, 6.3, 'Algorithms:', ha='center', fontweight='bold', fontsize=9)
    ax.text(7, 5.8, '• ANN/MLP (1990s)', ha='center', fontsize=9)
    ax.text(7, 5.3, '• SVM (2000s)', ha='center', fontsize=9)
    ax.text(7, 4.8, '• LSTM/GRU (2015+)', ha='center', fontsize=9)
    ax.text(7, 4.3, '• XGBoost', ha='center', fontsize=9)
    ax.text(7, 3.8, '• CNN', ha='center', fontsize=9)
    ax.text(7, 3.3, '━'*25, ha='center')
    ax.text(7, 2.8, 'Black-box learning', ha='center', fontsize=8, style='italic')

    # Hybrid (Right)
    rect3 = mpatches.FancyBboxPatch((9.5, 2.5), 4, 5.5, boxstyle="round,pad=0.1",
                                    edgecolor='black', facecolor=hybrid_color, alpha=0.3, linewidth=2)
    ax.add_patch(rect3)
    ax.text(11.5, 7.8, 'HYBRID / ENSEMBLE', ha='center', fontweight='bold', fontsize=11)
    ax.text(11.5, 7.3, '720 papers (19.2%)', ha='center', fontsize=10)
    ax.text(11.5, 6.8, '━'*25, ha='center')
    ax.text(11.5, 6.3, 'Methods:', ha='center', fontweight='bold', fontsize=9)
    ax.text(11.5, 5.8, '• Wavelet-ML', ha='center', fontsize=9)
    ax.text(11.5, 5.3, '• Physical-ML', ha='center', fontsize=9)
    ax.text(11.5, 4.8, '• CNN-LSTM', ha='center', fontsize=9)
    ax.text(11.5, 4.3, '• Decomposition', ha='center', fontsize=9)
    ax.text(11.5, 3.8, '• Ensemble', ha='center', fontsize=9)
    ax.text(11.5, 3.3, '━'*25, ha='center')
    ax.text(11.5, 2.8, 'Fastest growing ⬆', ha='center', fontsize=8, style='italic')

    # Unclassified (Bottom)
    rect4 = mpatches.FancyBboxPatch((2, 0.5), 10, 1.5, boxstyle="round,pad=0.1",
                                    edgecolor='black', facecolor=unclassified_color, alpha=0.3, linewidth=2)
    ax.add_patch(rect4)
    ax.text(7, 1.6, 'UNCLASSIFIED / IMPLICIT', ha='center', fontweight='bold', fontsize=11)
    ax.text(7, 1.1, '1,669 papers (44.6%) - Physical models used as benchmarks, multi-method studies',
            ha='center', fontsize=9)

    # Evolution arrows
    ax.annotate('', xy=(5, 5), xytext=(4.5, 5),
                arrowprops=dict(arrowstyle='->', lw=2, color='black'))
    ax.annotate('', xy=(9.5, 5), xytext=(9, 5),
                arrowprops=dict(arrowstyle='->', lw=2, color='black'))

    # Evolution label
    ax.text(7, 1.8, '━━━ Evolution of Modeling Paradigm ━━━', ha='center', fontsize=9, style='italic')

    plt.tight_layout()
    plt.savefig('/mnt/d/openalex/figures/modeling_paradigms.png', dpi=300, bbox_inches='tight', facecolor='white')
    print("Diagram saved to: /mnt/d/openalex/figures/modeling_paradigms.png")
    sys.exit(0)

# Check for API key
api_key = os.environ.get('OPENROUTER_API_KEY')
if not api_key:
    print("Note: OPENROUTER_API_KEY not set, using fallback matplotlib diagram")
    # The fallback is handled in the except block above
    sys.exit(0)

# Initialize generator
generator = ScientificSchematicGenerator(api_key=api_key, verbose=True)

# Generate diagram
results = generator.generate_iterative(
    user_prompt='''Flow forecasting modeling techniques classification diagram.

Show THREE MAIN PARADIGMS as distinct colored sections:

1. PHYSICAL PROCESS-BASED MODELS (Left, blue color scheme):
   - Title: "Physical/Process-Based (42 papers, 1.1%)"
   - Models listed: SHE/MIKE SHE, VIC, TOPMODEL, HEC-HMS, SWAT
   - Characteristics: Governing equations, distributed modeling

2. DATA-DRIVEN MODELS (Center, green color scheme):
   - Title: "Data-Driven/ML (1,314 papers, 35.1%)"
   - Models listed: ANN/MLP, LSTM/GRU, SVM, XGBoost, CNN
   - Evolution: 1990s ANN → 2000s SVM → 2015+ Deep Learning

3. HYBRID MODELS (Right, orange color scheme):
   - Title: "Hybrid/Ensemble (720 papers, 19.2%)"
   - Methods listed: Wavelet-ML, Physical-ML, CNN-LSTM, Decomposition-Ensemble
   - Growth: Fastest growing paradigm

At the TOP: "Total Publications: 3,745" in bold

At the BOTTOM: "Unclassified/Implicit: 1,669 papers (44.6%)"

Use arrows or flow lines showing the evolution from left to right.
Use clean, professional scientific style with clear labels.
Color coding: Blue (physical), Green (data-driven), Orange (hybrid).
Include publication counts and percentages for each category.''',
    output_path='/mnt/d/openalex/figures/modeling_paradigms.png',
    iterations=2,
    doc_type='journal'
)

print('\n=== GENERATION COMPLETE ===')
print(f'Final Score: {results["final_score"]}/10')
print(f'Final Image: {results["final_image"]}')
