import matplotlib.pyplot as plt
import numpy as np

# Set up style
fig, ax = plt.subplots(figsize=(13, 8), dpi=300)

# Tasks data: (Name, Start Week, Duration, Color Category)
# Categories: 0: Prep (Grey/Slate), 1: Release 1 (Blue), 2: Release 2 (Teal)
tasks = [
    # Sprint 0 (Weeks 0-2)
    ("Requirements Specification & Actor Analysis", 0, 2, 0),
    ("Use Case Modeling & Backlog Definition", 0, 2, 0),
    ("System Architecture & Dev Env Setup", 0.5, 1.5, 0),
    
    # Sprint 1 (Weeks 2-4)
    ("Docker Compose & Database Setup (Mongo/PG)", 2, 1.0, 1),
    ("Keycloak IAM Configuration & Integration", 2.0, 1.8, 1),
    ("Admin Account Approval & User Management CRUD", 2.2, 1.8, 1),
    
    # Sprint 2 (Weeks 4-6)
    ("CV File Upload & Storage (Alfresco Integration)", 4.0, 1.2, 1),
    ("CV Parser Engine (Apache PDFBox/POI Heuristics)", 4.2, 1.8, 1),
    ("Candidate Profile Views & Pipeline Status UI", 4.5, 1.5, 1),
    ("Recruitment Statistics Dashboard", 5.0, 1.0, 1),
    
    # Sprint 3 (Weeks 6-8)
    ("Ollama & Vector Embedding Integration", 6.0, 1.2, 2),
    ("Semantic Search & NLP Query Implementation", 6.2, 1.8, 2),
    ("Multi-Criteria Ranking & Scoring Engine", 6.5, 1.5, 2),
    ("Candidate Side-by-Side Comparison Module", 7.0, 1.0, 2),
    
    # Sprint 4 (Weeks 8-10)
    ("Immutable Audit Trail & Admin Log Console", 8.0, 1.2, 2),
    ("AI-Powered Interview Kit Generator", 8.2, 1.8, 2),
    ("Conversational Floating Chat Assistant (LLM)", 8.4, 1.6, 2),
    ("PDF/CSV Report Export (Shortlists & Audit Logs)", 8.5, 1.5, 2),
    ("System Diagnostics & Maintenance Panel", 9.0, 1.0, 2)
]

# Sort tasks in reverse order so they print from top to bottom
tasks = tasks[::-1]

# Colors for categories
colors = {
    0: '#718096',  # Cool Slate Grey for Prep
    1: '#3182ce',  # Classic Blue for Release 1
    2: '#319795'   # Deep Teal for Release 2
}

y_ticks = range(len(tasks))
task_names = [t[0] for t in tasks]

# Draw bars
for i, (name, start, duration, cat) in enumerate(tasks):
    ax.barh(i, duration, left=start, align='center', alpha=0.9, color=colors[cat], edgecolor='#2d3748', linewidth=0.7, height=0.55)

# Set labels and title
ax.set_yticks(y_ticks)
ax.set_yticklabels(task_names, fontsize=10.5, fontweight='medium', color='#2d3748')
ax.set_xlabel('Project Timeline (Weeks)', fontsize=12, fontweight='bold', labelpad=12, color='#2d3748')

# Configure X-axis to show weeks clearly
ax.set_xlim(0, 10)
ax.set_xticks(range(11))
ax.set_xticklabels([f"Week {i}" for i in range(11)], fontsize=10, color='#2d3748')

# Grid lines
ax.xaxis.grid(True, linestyle='--', alpha=0.6, color='#cbd5e0')
ax.yaxis.grid(False)

# Add Sprint markers / shading at the top or background
for sprint_num, start_wk in enumerate(range(0, 10, 2)):
    # Add vertical line dividers between sprints
    ax.axvline(x=start_wk, color='#718096', linestyle='-', alpha=0.4, linewidth=1.2)
    
    # Add background shade for sprints
    ax.axvspan(start_wk, start_wk+2, fill=True, color='#f7fafc' if sprint_num % 2 == 0 else '#edf2f7', alpha=0.4, zorder=-1)
    
    # Label Sprints at the top
    ax.text(start_wk + 1, len(tasks) - 0.3, f"Sprint {sprint_num}", 
            horizontalalignment='center', verticalalignment='center',
            fontsize=10.5, fontweight='bold', color='#1a202c')

# Add final vertical line
ax.axvline(x=10, color='#718096', linestyle='-', alpha=0.4, linewidth=1.2)

# Remove top and right spines
for spine in ['top', 'right']:
    ax.spines[spine].set_visible(False)
ax.spines['left'].set_color('#718096')
ax.spines['bottom'].set_color('#718096')

# Title (aesthetic and professional)
fig.suptitle('PROJECT GANTT CHART (CHRONOGRAM)', fontsize=14, fontweight='bold', color='#1a202c', y=0.96)
ax.set_title('CV Filter Management Platform Development Lifecycle (10 Weeks)', fontsize=11, color='#4a5568', pad=22)

# Legend
from matplotlib.patches import Patch
legend_elements = [
    Patch(facecolor=colors[0], edgecolor='#2d3748', linewidth=0.7, label='Sprint 0: Project Preparation'),
    Patch(facecolor=colors[1], edgecolor='#2d3748', linewidth=0.7, label='Release 1: Core Platform Development'),
    Patch(facecolor=colors[2], edgecolor='#2d3748', linewidth=0.7, label='Release 2: AI Features & Administration')
]
ax.legend(handles=legend_elements, loc='lower left', frameon=True, facecolor='white', edgecolor='#cbd5e0', fontsize=9.5)

plt.tight_layout()
plt.savefig('figures/gantt.png', dpi=300, bbox_inches='tight')
print("Gantt chart successfully saved to figures/gantt.png")
