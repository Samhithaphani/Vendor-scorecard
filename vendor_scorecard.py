"""
Project 3: Vendor / Supplier Performance Scorecard
===================================================
Weighted scoring system for supply chain vendors across quality,
delivery, cost, and compliance metrics.

"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch
import warnings
warnings.filterwarnings('ignore')

np.random.seed(77)


vendor_names = [
    'Apex Logistics', 'BlueStar Supplies', 'CoreFlex Mfg', 'Delta Components',
    'EastWest Trade', 'FirmGrip Parts', 'GlobalEdge Co', 'HorizonPack',
    'Indus Materials', 'JetSpeed Cargo', 'KraftLine Co', 'LeanSupply Ltd'
]

categories = ['Raw Materials', 'Packaging', 'Logistics', 'Components', 'Consumables']

def generate_vendor_data():
    records = []
    for name in vendor_names:
        tier = np.random.choice(['A', 'B', 'C'], p=[0.3, 0.45, 0.25])
        if tier == 'A':
            base_quality     = np.random.uniform(85, 98)
            base_otd         = np.random.uniform(88, 99)
            base_cost_var    = np.random.uniform(-5, 5)
            base_compliance  = np.random.uniform(88, 100)
            base_defect_rate = np.random.uniform(0.5, 2.5)
        elif tier == 'B':
            base_quality     = np.random.uniform(70, 87)
            base_otd         = np.random.uniform(72, 89)
            base_cost_var    = np.random.uniform(-3, 12)
            base_compliance  = np.random.uniform(72, 90)
            base_defect_rate = np.random.uniform(2.0, 6.0)
        else:
            base_quality     = np.random.uniform(50, 72)
            base_otd         = np.random.uniform(55, 74)
            base_cost_var    = np.random.uniform(5, 20)
            base_compliance  = np.random.uniform(55, 75)
            base_defect_rate = np.random.uniform(5.0, 12.0)

        records.append({
            'vendor':             name,
            'category':           np.random.choice(categories),
            'tier':               tier,
            'quality_score':      round(np.clip(base_quality + np.random.normal(0,2), 0, 100), 1),
            'on_time_delivery':   round(np.clip(base_otd + np.random.normal(0,2), 0, 100), 1),
            'cost_variance_pct':  round(base_cost_var + np.random.normal(0,1.5), 2),
            'defect_rate_pct':    round(np.clip(base_defect_rate + np.random.normal(0,0.5), 0, 15), 2),
            'compliance_score':   round(np.clip(base_compliance + np.random.normal(0,2), 0, 100), 1),
            'response_time_hrs':  round(np.clip(np.random.exponential(8) + 1, 1, 72), 1),
            'years_as_vendor':    np.random.randint(1, 15),
            'annual_spend_lakhs': round(np.random.uniform(5, 200), 1)
        })

    return pd.DataFrame(records)

df = generate_vendor_data()



WEIGHTS = {
    'quality_score':    0.30,
    'on_time_delivery': 0.25,
    'cost_score':       0.20,
    'compliance_score': 0.15,
    'responsiveness':   0.10,
}

# Normalise cost variance (lower is better → invert)
df['cost_score']     = np.clip(100 - df['cost_variance_pct'] * 3, 0, 100)
# Normalise response time (lower = better)
df['responsiveness'] = np.clip(100 - df['response_time_hrs'] * 1.2, 0, 100)

df['weighted_score'] = (
    df['quality_score']    * WEIGHTS['quality_score'] +
    df['on_time_delivery'] * WEIGHTS['on_time_delivery'] +
    df['cost_score']       * WEIGHTS['cost_score'] +
    df['compliance_score'] * WEIGHTS['compliance_score'] +
    df['responsiveness']   * WEIGHTS['responsiveness']
).round(1)

def classify(score):
    if score >= 80:   return 'Preferred Vendor'
    elif score >= 65: return 'Approved Vendor'
    elif score >= 50: return 'Conditional'
    else:             return 'Under Review'

df['classification'] = df['weighted_score'].apply(classify)
df = df.sort_values('weighted_score', ascending=False).reset_index(drop=True)
df.to_csv('vendor_scorecard.csv', index=False)
print("✅ Vendor scorecard created\n")



fig, axes = plt.subplots(2, 2, figsize=(16, 11))
fig.suptitle('Vendor Performance Scorecard\nSupply Chain Analytics | Samhitha Phani Bondalapati',
             fontsize=14, fontweight='bold', y=0.99)
fig.patch.set_facecolor('#F8F9FA')

cls_colors = {
    'Preferred Vendor': '#1D9E75',
    'Approved Vendor':  '#1F4E79',
    'Conditional':      '#EF9F27',
    'Under Review':     '#E24B4A'
}

# Chart 1: Overall vendor ranking
ax1 = axes[0, 0]
ax1.set_facecolor('white')
bar_colors = [cls_colors[c] for c in df['classification']]
bars = ax1.barh(df['vendor'], df['weighted_score'], color=bar_colors,
                edgecolor='white', height=0.65)
ax1.axvline(x=80, color='#1D9E75', linestyle='--', alpha=0.5, linewidth=1)
ax1.axvline(x=65, color='#EF9F27', linestyle='--', alpha=0.5, linewidth=1)
ax1.axvline(x=50, color='#E24B4A', linestyle='--', alpha=0.5, linewidth=1)
ax1.set_xlim(0, 115)
for bar, score in zip(bars, df['weighted_score']):
    ax1.text(bar.get_width() + 1, bar.get_y() + bar.get_height()/2,
             f'{score}', va='center', fontsize=9, fontweight='bold')
patches = [mpatches.Patch(color=v, label=k) for k,v in cls_colors.items()]
ax1.legend(handles=patches, fontsize=7, loc='lower right')
ax1.set_title('Overall Vendor Ranking (Weighted Score)', fontweight='bold')
ax1.spines[['top','right']].set_visible(False)

# Chart 2: Radar-style metric comparison (top 4 vendors)
ax2 = axes[0, 1]
ax2.set_facecolor('white')
top4 = df.head(4)
metrics = ['quality_score', 'on_time_delivery', 'cost_score', 'compliance_score', 'responsiveness']
metric_labels = ['Quality', 'On-Time\nDelivery', 'Cost\nScore', 'Compliance', 'Responsiveness']
x = np.arange(len(metrics))
width = 0.18
colors4 = ['#1D9E75', '#1F4E79', '#EF9F27', '#7F77DD']
for i, (_, row) in enumerate(top4.iterrows()):
    vals = [row[m] for m in metrics]
    ax2.bar(x + i*width, vals, width, label=row['vendor'],
            color=colors4[i], alpha=0.85, edgecolor='white')
ax2.set_xticks(x + width*1.5)
ax2.set_xticklabels(metric_labels, fontsize=9)
ax2.set_ylim(0, 115)
ax2.axhline(y=80, color='gray', linestyle='--', alpha=0.3)
ax2.legend(fontsize=8)
ax2.set_title('Metric Breakdown — Top 4 Vendors', fontweight='bold')
ax2.spines[['top','right']].set_visible(False)

# Chart 3: Defect rate vs spend (risk bubble)
ax3 = axes[1, 0]
ax3.set_facecolor('white')
bubble_colors = [cls_colors[c] for c in df['classification']]
scatter = ax3.scatter(df['annual_spend_lakhs'], df['defect_rate_pct'],
                      s=df['weighted_score']*3, c=bubble_colors,
                      alpha=0.75, edgecolors='white', linewidth=1)
for _, row in df.iterrows():
    ax3.annotate(row['vendor'].split()[0], (row['annual_spend_lakhs'], row['defect_rate_pct']),
                 fontsize=7, ha='center', va='bottom', alpha=0.8)
ax3.axhline(y=5, color='#E24B4A', linestyle='--', alpha=0.5, label='Defect threshold (5%)')
ax3.set_xlabel('Annual Spend (₹ Lakhs)')
ax3.set_ylabel('Defect Rate (%)')
ax3.set_title('Risk Matrix: Spend vs Defect Rate\n(Bubble size = Weighted Score)', fontweight='bold')
ax3.legend(fontsize=8)
ax3.spines[['top','right']].set_visible(False)

# Chart 4: Classification summary
ax4 = axes[1, 1]
ax4.set_facecolor('white')
cls_counts = df['classification'].value_counts()
wedge_colors = [cls_colors[c] for c in cls_counts.index]
wedges, texts, autotexts = ax4.pie(cls_counts.values, labels=cls_counts.index,
                                    colors=wedge_colors, autopct='%1.0f%%',
                                    startangle=90, pctdistance=0.75,
                                    wedgeprops={'edgecolor':'white','linewidth':2})
for text in texts:      text.set_fontsize(9)
for atext in autotexts: atext.set_fontsize(9); atext.set_fontweight('bold')
ax4.set_title('Vendor Classification Distribution', fontweight='bold')

plt.tight_layout()
plt.savefig('vendor_scorecard_analysis.png', dpi=150, bbox_inches='tight',
            facecolor='#F8F9FA')
plt.close()
print("✅ Chart saved: vendor_scorecard_analysis.png")

print("\n" + "="*55)
print("  SCORECARD SUMMARY")
print("="*55)
print(df[['vendor','weighted_score','classification']].to_string(index=False))
print("\n📌 Key Finding:")
preferred = df[df['classification']=='Preferred Vendor']['vendor'].tolist()
review    = df[df['classification']=='Under Review']['vendor'].tolist()
print(f"   Preferred Vendors: {', '.join(preferred)}")
if review:
    print(f"   Under Review (action needed): {', '.join(review)}")
print("="*55)
