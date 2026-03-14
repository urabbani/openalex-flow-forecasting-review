#!/usr/bin/env python3
"""
Analyze OpenAlex flow forecasting publications for literature review.
Categorizes by modeling technique and geographic context.
"""

import pandas as pd
import json
from collections import defaultdict, Counter

# Load data
df = pd.read_csv('/mnt/d/openalex/01_OpenAlex.csv')

print(f"Total publications: {len(df)}")
print(f"Columns: {list(df.columns)}")
print("\n" + "="*80 + "\n")

# Key fields for analysis
key_fields = ['display_name', 'publication_year', 'primary_location.source.display_name',
              'cited_by_count', 'authorships.institutions.display_name',
              'authorships.countries']

# Display sample data
print("Sample publication data:")
for idx, row in df.head(5).iterrows():
    print(f"\n--- Publication {idx + 1} ---")
    print(f"Title: {row.get('display_name', 'N/A')}")
    print(f"Year: {row.get('publication_year', 'N/A')}")
    print(f"Source: {row.get('primary_location.source.display_name', 'N/A')}")
    print(f"Citations: {row.get('cited_by_count', 'N/A')}")

print("\n" + "="*80 + "\n")

# Analyze publication years
print("Publication year distribution:")
year_counts = df['publication_year'].value_counts().sort_index()
for year, count in year_counts.items():
    print(f"  {year}: {count} publications")

print("\n" + "="*80 + "\n")

# Top journals by publication count
print("Top journals by publication count:")
journal_counts = df['primary_location.source.display_name'].value_counts().head(10)
for journal, count in journal_counts.items():
    print(f"  {journal}: {count}")

print("\n" + "="*80 + "\n")

# Most cited papers
print("Most cited papers (Top 15):")
top_cited = df.nlargest(15, 'cited_by_count')[['display_name', 'cited_by_count', 'publication_year', 'primary_location.source.display_name']]
for idx, row in top_cited.iterrows():
    print(f"\n  {row['cited_by_count']} citations ({row['publication_year']})")
    print(f"  {row['display_name']}")
    print(f"  Source: {row['primary_location.source.display_name']}")

print("\n" + "="*80 + "\n")

# Analyze countries mentioned
print("Countries mentioned in authorships:")
all_countries = []
for countries in df['authorships.countries'].dropna():
    if pd.notna(countries):
        country_list = str(countries).split('|')
        all_countries.extend([c.strip() for c in country_list if c.strip()])

country_counts = Counter(all_countries)
print("Top 15 countries:")
for country, count in country_counts.most_common(15):
    print(f"  {country}: {count}")

print("\n" + "="*80 + "\n")

# Analyze institutions
print("Top institutions by authorship count:")
all_institutions = []
for institutions in df['authorships.institutions.display_name'].dropna():
    if pd.notna(institutions):
        inst_list = str(institutions).split('|')
        all_institutions.extend([i.strip() for i in inst_list if i.strip()])

inst_counts = Counter(all_institutions)
print("Top 15 institutions:")
for inst, count in inst_counts.most_common(15):
    print(f"  {inst}: {count}")

print("\n" + "="*80 + "\n")

# Categorize by modeling technique based on title keywords
physical_keywords = ['physically based', 'process-based', 'hydrodynamic', 'distributed model',
                    'HEC-HMS', 'SWAT', 'VIC', 'TOPMODEL', 'SHE', 'MIKE SHE',
                    'physical process', 'mechanistic', 'deterministic']

data_driven_keywords = ['artificial neural network', 'ANN', 'machine learning', 'deep learning',
                        'LSTM', 'long short-term memory', 'convolutional', 'CNN', 'RNN',
                        'support vector machine', 'SVM', 'random forest', 'gradient boosting',
                        'XGBoost', 'extreme gradient boosting', 'data-driven', 'neural network',
                        'Gaussian process', 'k-nearest', 'kNN', 'regression tree']

hybrid_keywords = ['hybrid', 'ensemble', 'coupled', 'integrated', 'combined',
                   'wavelet', 'decomposition', 'EMD', 'VMD', 'WD',
                   'data assimilation', 'post-processing', 'pre-processing',
                   'fusion', 'hybridization']

# Physical models
physical_papers = []
data_driven_papers = []
hybrid_papers = []

for idx, row in df.iterrows():
    title = str(row.get('display_name', '')).lower()
    year = row.get('publication_year', 'N/A')
    citations = row.get('cited_by_count', 0)
    source = row.get('primary_location.source.display_name', 'N/A')

    paper_info = {
        'title': row.get('display_name', 'N/A'),
        'year': year,
        'citations': citations,
        'source': source,
        'id': row.get('id', 'N/A')
    }

    is_physical = any(kw in title for kw in physical_keywords)
    is_data_driven = any(kw in title for kw in data_driven_keywords)
    is_hybrid = any(kw in title for kw in hybrid_keywords)

    if is_hybrid:
        hybrid_papers.append(paper_info)
    elif is_physical:
        physical_papers.append(paper_info)
    elif is_data_driven:
        data_driven_papers.append(paper_info)

# Also check for papers that might be physical but don't have explicit keywords
# (many hydrological forecasting papers use conceptual models like HBV, Xinanjiang, etc.)
conceptual_models = ['HBV', 'Xinanjiang', 'Sacramento', 'Bucket model', 'conceptual model',
                     'rainfall-runoff', 'lumped model']

print("Modeling technique classification:")
print(f"  Physical/Process-based: {len(physical_papers)} papers")
print(f"  Data-driven/ML-based: {len(data_driven_papers)} papers")
print(f"  Hybrid/Ensemble: {len(hybrid_papers)} papers")
print(f"  Unclassified (need manual review): {len(df) - len(physical_papers) - len(data_driven_papers) - len(hybrid_papers)} papers")

print("\n" + "="*80 + "\n")

# Top data-driven papers by citations
print("Top data-driven papers by citations:")
sorted_dd = sorted(data_driven_papers, key=lambda x: x['citations'], reverse=True)[:15]
for i, paper in enumerate(sorted_dd, 1):
    print(f"\n  {i}. {paper['citations']} citations ({paper['year']})")
    print(f"     {paper['title']}")
    print(f"     {paper['source']}")

print("\n" + "="*80 + "\n")

# Top hybrid papers by citations
print("Top hybrid/ensemble papers by citations:")
sorted_hybrid = sorted(hybrid_papers, key=lambda x: x['citations'], reverse=True)[:15]
for i, paper in enumerate(sorted_hybrid, 1):
    print(f"\n  {i}. {paper['citations']} citations ({paper['year']})")
    print(f"     {paper['title']}")
    print(f"     {paper['source']}")

print("\n" + "="*80 + "\n")

# Geographic context analysis
print("\nGeographic Context Analysis:")
print("="*80 + "\n")

# Count papers by study area based on title keywords
global_keywords = ['continental', 'global', 'worldwide', 'continental scale', 'multi-continent']
regional_keywords = ['regional', 'basin', 'watershed', 'catchment', 'river basin',
                     'multiple basin', 'multi-basin', 'large river']
local_keywords = ['station', 'site', 'single', 'specific', 'individual', 'point']

# Also look for specific geographic regions in titles
regions = {
    'China': ['china', 'yangtze', 'yellow river', 'pearl river', 'yellow river'],
    'USA': ['usa', 'united states', 'america', 'colorado', 'mississippi', 'california'],
    'Europe': ['europe', 'european', 'danube', 'rhine', 'alpine'],
    'India': ['india', 'indian', 'ganges', 'godavari'],
    'Canada': ['canada', 'canadian'],
    'Australia': ['australia', 'australian', 'murray-darling'],
    'Middle East': ['turkey', 'iran', 'iraq', 'middle east'],
    'Southeast Asia': ['thailand', 'vietnam', 'mekong'],
}

global_papers = []
regional_papers = []
local_papers = []
regional_counts = defaultdict(int)

for idx, row in df.iterrows():
    title = str(row.get('display_name', '')).lower()
    year = row.get('publication_year', 'N/A')
    citations = row.get('cited_by_count', 0)

    paper_info = {
        'title': row.get('display_name', 'N/A'),
        'year': year,
        'citations': citations,
        'source': row.get('primary_location.source.display_name', 'N/A')
    }

    is_global = any(kw in title for kw in global_keywords)
    is_regional = any(kw in title for kw in regional_keywords)
    is_local = any(kw in title for kw in local_keywords)

    # Also check for specific regions
    for region, keywords in regions.items():
        if any(kw in title for kw in keywords):
            regional_counts[region] += 1
            if not is_global:
                is_regional = True
            break

    if is_global:
        global_papers.append(paper_info)
    elif is_regional:
        regional_papers.append(paper_info)
    elif is_local:
        local_papers.append(paper_info)

print(f"Global scale studies: {len(global_papers)}")
print(f"Regional scale studies: {len(regional_papers)}")
print(f"Local scale studies: {len(local_papers)}")
print(f"  Unclassified scale: {len(df) - len(global_papers) - len(regional_papers) - len(local_papers)}")

print("\nRegional distribution:")
for region, count in sorted(regional_counts.items(), key=lambda x: x[1], reverse=True):
    print(f"  {region}: {count} papers")

print("\n" + "="*80 + "\n")

# Temporal trends by technique
print("\nTemporal trends by modeling technique:")
print("="*80 + "\n")

# Data-driven by year
dd_years = defaultdict(int)
for paper in data_driven_papers:
    if paper['year'] != 'N/A':
        dd_years[paper['year']] += 1

# Hybrid by year
hybrid_years = defaultdict(int)
for paper in hybrid_papers:
    if paper['year'] != 'N/A':
        hybrid_years[paper['year']] += 1

print("\nData-driven papers by year:")
for year in sorted(dd_years.keys()):
    print(f"  {year}: {dd_years[year]}")

print("\nHybrid papers by year:")
for year in sorted(hybrid_years.keys()):
    print(f"  {year}: {hybrid_years[year]}")

# Save detailed categorization to JSON
output = {
    'total_publications': int(len(df)),
    'physical_models': physical_papers,
    'data_driven': data_driven_papers,
    'hybrid': hybrid_papers,
    'global_scale': global_papers,
    'regional_scale': regional_papers,
    'local_scale': local_papers,
    'year_distribution': year_counts.to_dict(),
    'country_distribution': dict(country_counts.most_common(20)),
    'institution_distribution': dict(inst_counts.most_common(20))
}

with open('/mnt/d/openalex/categorization_results.json', 'w') as f:
    json.dump(output, f, indent=2)

print("\n" + "="*80 + "\n")
print("Detailed results saved to: /mnt/d/openalex/categorization_results.json")
