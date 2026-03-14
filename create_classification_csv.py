#!/usr/bin/env python3
"""
Generate detailed classification CSV for flow forecasting publications.
Each study is classified according to modeling technique and geographic context.
"""

import pandas as pd
import json

# Load data
df = pd.read_csv('/mnt/d/openalex/01_OpenAlex.csv')

print(f"Processing {len(df)} publications...")

# Classification keywords
physical_keywords = ['physically based', 'process-based', 'hydrodynamic', 'distributed model',
                    'HEC-HMS', 'SWAT', 'VIC', 'TOPMODEL', 'SHE', 'MIKE SHE',
                    'physical process', 'mechanistic', 'deterministic',
                    'HBV model', 'Xinanjiang', 'Sacramento', 'conceptual model',
                    'rainfall-runoff model', 'lumped model']

data_driven_keywords = ['artificial neural network', 'ANN', 'machine learning', 'deep learning',
                        'LSTM', 'long short-term memory', 'convolutional', 'CNN', 'RNN',
                        'support vector machine', 'SVM', 'random forest', 'gradient boosting',
                        'XGBoost', 'extreme gradient boosting', 'data-driven', 'neural network',
                        'Gaussian process', 'k-nearest', 'kNN', 'regression tree',
                        'multilayer perceptron', 'MLP', 'feedforward', 'backpropagation',
                        'wavelet network', 'fuzzy inference', 'neuro-fuzzy', 'ANFIS']

hybrid_keywords = ['hybrid', 'ensemble', 'coupled', 'integrated', 'combined',
                   'wavelet', 'decomposition', 'EMD', 'VMD', 'WD',
                   'data assimilation', 'post-processing', 'pre-processing',
                   'fusion', 'hybridization', 'conjunction model',
                   'stacking', 'bagging', 'boosting', 'super learning']

# Geographic scale keywords
global_keywords = ['continental', 'global', 'worldwide', 'continental scale',
                  'multi-continent', 'global scale', 'large-scale',
                  'continental united states', 'conus']

regional_keywords = ['regional', 'basin', 'watershed', 'catchment', 'river basin',
                     'multi-basin', 'watershed-scale', 'river basin scale']

local_keywords = ['station', 'site-specific', 'single station', 'individual station',
                  'point scale', 'local scale', 'gauge', 'streamgage']

# Specific regions for classification
region_mapping = {
    'China': ['china', 'yangtze', 'yellow river', 'pearl river', 'yangtze river',
              'three gorges', 'three gorges dam', 'xiangjiang', 'hanjiang',
              'huanghe', 'changjiang', 'zhujiang', 'yalu river'],
    'USA': ['usa', 'united states', 'america', 'colorado', 'mississippi',
            'missouri river', 'columbia river', 'snake river', 'potomac',
            'sacramento', 'san joaquin', 'colorado river', 'rio grande',
            'susquehanna', 'ohio river', 'tennessee river', 'alabama',
            'arizona', 'california', 'texas', 'iowa', 'illinois', 'kansas'],
    'India': ['india', 'indian', 'ganges', 'godavari', 'brahmaputra',
              'krishna', 'mahanadi', 'narmada', 'tapi', 'cauvery', 'yamuna'],
    'Europe': ['europe', 'european', 'danube', 'rhine', 'rhone', 'po',
               'elbe', 'tagus', 'douro', 'loire', 'seine', 'meuse',
               'volga', 'dnieper', 'don', 'ural', 'sava', 'tisza',
               'alpine', 'carpathian'],
    'Canada': ['canada', 'canadian', 'mackenzie', 'saskatchewan', 'nelson',
               'columbia river canada', 'fraser', 'skeena', 'churchill',
               'st. lawrence', 'saint lawrence', 'ottawa', 'peace',
               'athabasca', 'yukon'],
    'Australia': ['australia', 'australian', 'murray', 'murray-darling',
                 'darling', 'murrumbidgee', 'lachlan', 'fitzroy',
                 'clarence', 'hawkesbury', 'snowy', 'murder'],
    'Middle East': ['turkey', 'türkiye', 'iran', 'iraq', 'syria', 'jordan',
                   'tigris', 'euphrates', 'orontes', 'kızılırmak',
                   'sakarya', 'seyhan', 'cüneyhan'],
    'Southeast Asia': ['thailand', 'vietnam', 'laos', 'cambodia', 'myanmar',
                      'mekong', 'chaophraya', 'salween', 'irrawaddy'],
    'South America': ['brazil', 'argentina', 'chile', 'peru', 'colombia',
                     'amazon', 'orinoco', 'parana', 'paraguay', 'uruguay',
                     'magdalena', 'sao francisco'],
    'Africa': ['nile', 'congo', 'niger', 'zambezi', 'volta', 'orange',
              'limpopo', 'okavango', 'senegal', 'gambia', 'chad',
              'ethiopia', 'kenya', 'south africa', 'morocco', 'egypt'],
    'Japan': ['japan', 'japanese', 'shinano', 'tone', 'ishikari',
             'kiso', 'nagara', 'yodo', 'abe'],
    'Korea': ['korea', 'korean', 'han river', 'nakdong', 'geum',
             'seomjin', 'yeongsan'],
    'Russia': ['russia', 'russian', 'siberia', 'ob', 'yenisei', 'lena',
             'kolyma', 'indigirka', 'pechora', 'northern dvina'],
}

# Initialize classification lists
classifications = []

for idx, row in df.iterrows():
    title = str(row.get('display_name', '')).lower()
    year = row.get('publication_year', 'N/A')
    citations = row.get('cited_by_count', 0)
    source = row.get('primary_location.source.display_name', 'N/A')
    doi = row.get('doi', 'N/A')
    paper_id = row.get('id', 'N/A')

    # Classify modeling technique
    modeling_class = 'Unclassified'
    modeling_detail = []
    is_hybrid = False
    is_physical = False
    is_data_driven = False

    # Check for hybrid first (has priority)
    for kw in hybrid_keywords:
        if kw in title:
            is_hybrid = True
            if 'wavelet' in kw:
                modeling_detail.append('Wavelet-ML')
            elif 'decomposition' in kw or 'EMD' in kw or 'VMD' in kw:
                modeling_detail.append('Decomposition-Ensemble')
            elif 'ensemble' in kw or 'coupled' in kw or 'integrated' in kw:
                modeling_detail.append('Ensemble')

    # Check for physical models
    for kw in physical_keywords:
        if kw in title:
            is_physical = True
            if 'SHE' in kw or 'MIKE SHE' in kw:
                modeling_detail.append('SHE/MIKE SHE')
            elif 'VIC' in kw:
                modeling_detail.append('VIC')
            elif 'TOPMODEL' in kw:
                modeling_detail.append('TOPMODEL')
            elif 'HEC-HMS' in kw:
                modeling_detail.append('HEC-HMS')
            elif 'SWAT' in kw:
                modeling_detail.append('SWAT')
            elif 'HBV' in kw:
                modeling_detail.append('HBV')
            elif 'Xinanjiang' in kw:
                modeling_detail.append('Xinanjiang')
            elif 'conceptual' in kw:
                modeling_detail.append('Conceptual Model')
            elif 'distributed' in kw:
                modeling_detail.append('Distributed Model')
            else:
                modeling_detail.append('Physical Process-Based')

    # Check for data-driven methods
    for kw in data_driven_keywords:
        if kw in title:
            is_data_driven = True
            if 'LSTM' in kw or 'long short-term' in kw:
                modeling_detail.append('LSTM')
            elif 'GRU' in kw or 'gated recurrent' in kw:
                modeling_detail.append('GRU')
            elif 'CNN' in kw or 'convolutional' in kw:
                modeling_detail.append('CNN')
            elif 'SVM' in kw or 'support vector' in kw:
                modeling_detail.append('SVM')
            elif 'random forest' in kw:
                modeling_detail.append('Random Forest')
            elif 'XGBoost' in kw or 'gradient boosting' in kw:
                modeling_detail.append('Gradient Boosting')
            elif 'fuzzy' in kw:
                modeling_detail.append('Fuzzy System')
            elif 'ANN' in kw or 'artificial neural' in kw or 'neural network' in kw:
                modeling_detail.append('ANN')
            elif 'machine learning' in kw or 'ML' in kw:
                modeling_detail.append('Machine Learning')
            elif 'deep learning' in kw:
                modeling_detail.append('Deep Learning')

    # Determine primary classification
    if is_hybrid:
        if is_physical:
            modeling_class = 'Hybrid: Physical-ML'
        else:
            modeling_class = 'Hybrid: ML-Ensemble'
    elif is_physical:
        modeling_class = 'Physical Process-Based'
    elif is_data_driven:
        modeling_class = 'Data-Driven/ML'
    else:
        modeling_class = 'Unclassified'

    # Classify geographic scale
    geo_scale = 'Unclassified'
    geo_region = 'Unknown'

    # Check for global scale
    if any(kw in title for kw in global_keywords):
        geo_scale = 'Global/Continental'

    # Check for regional scale
    elif any(kw in title for kw in regional_keywords):
        geo_scale = 'Regional (Basin/Watershed)'

    # Check for local scale
    elif any(kw in title for kw in local_keywords):
        geo_scale = 'Local (Station-specific)'

    # Determine specific region
    for region, keywords in region_mapping.items():
        if any(kw in title for kw in keywords):
            geo_region = region
            break

    # Extract countries from authorships
    countries_raw = row.get('authorships.countries', '')
    if pd.notna(countries_raw):
        countries_list = str(countries_raw).split('|')
        countries_list = [c.strip() for c in countries_list if c.strip() and c.strip() != 'nan']
    else:
        countries_list = []

    # Extract institutions
    institutions_raw = row.get('authorships.institutions.display_name', '')
    if pd.notna(institutions_raw):
        inst_list = str(institutions_raw).split('|')
        inst_list = [i.strip() for i in inst_list if i.strip() and i.strip() != 'nan']
    else:
        inst_list = []

    # Determine publication decade
    if year != 'N/A':
        try:
            year_int = int(float(year))
            if 1990 <= year_int < 2000:
                decade = '1990s'
            elif 2000 <= year_int < 2010:
                decade = '2000s'
            elif 2010 <= year_int < 2020:
                decade = '2010s'
            elif 2020 <= year_int < 2030:
                decade = '2020s'
            else:
                decade = f'{year_int}s'
        except:
            decade = 'Unknown'
    else:
        decade = 'Unknown'

    # Determine citation impact tier
    if citations >= 500:
        impact_tier = 'Landmark (500+)'
    elif citations >= 200:
        impact_tier = 'Highly Cited (200+)'
    elif citations >= 100:
        impact_tier = 'Cited (100+)'
    elif citations >= 50:
        impact_tier = 'Moderate (50+)'
    elif citations >= 10:
        impact_tier = 'Some Impact (10+)'
    else:
        impact_tier = 'Low Impact (<10)'

    # Classify OA status
    oa_status = row.get('open_access.oa_status', 'Unknown')
    if pd.isna(oa_status):
        oa_status = 'Unknown'

    classifications.append({
        'OpenAlex_ID': paper_id,
        'Title': row.get('display_name', 'N/A'),
        'Year': year,
        'Decade': decade,
        'DOI': doi,
        'Source': source,
        'Citations': citations,
        'Impact_Tier': impact_tier,
        'Modeling_Class': modeling_class,
        'Modeling_Techniques': '; '.join(modeling_detail) if modeling_detail else 'N/A',
        'Geographic_Scale': geo_scale,
        'Study_Region': geo_region,
        'Countries': '; '.join(countries_list[:5]) if countries_list else 'N/A',
        'Primary_Institution': inst_list[0] if inst_list else 'N/A',
        'Open_Access_Status': oa_status,
        'FWCI': row.get('fwci', 'N/A'),
        'Language': row.get('language', 'N/A'),
        'Document_Type': row.get('type', 'N/A'),
        'Primary_Topic': row.get('primary_topic.display_name', 'N/A')
    })

# Create classification dataframe
class_df = pd.DataFrame(classifications)

# Save to CSV
output_path = '/mnt/d/openalex/publication_classifications.csv'
class_df.to_csv(output_path, index=False, encoding='utf-8')
print(f"\n✓ Classification CSV saved to: {output_path}")
print(f"  Total publications classified: {len(class_df)}")

# Print summary statistics
print("\n" + "="*80)
print("CLASSIFICATION SUMMARY")
print("="*80)

print("\nModeling Class Distribution:")
model_counts = class_df['Modeling_Class'].value_counts()
for cls, count in model_counts.items():
    pct = count / len(class_df) * 100
    print(f"  {cls}: {count} ({pct:.1f}%)")

print("\nGeographic Scale Distribution:")
scale_counts = class_df['Geographic_Scale'].value_counts()
for scale, count in scale_counts.items():
    pct = count / len(class_df) * 100
    print(f"  {scale}: {count} ({pct:.1f}%)")

print("\nStudy Region Distribution (Top 10):")
region_counts = class_df[class_df['Study_Region'] != 'Unknown']['Study_Region'].value_counts().head(10)
for region, count in region_counts.items():
    pct = count / len(class_df) * 100
    print(f"  {region}: {count} ({pct:.1f}%)")

print("\nDecade Distribution:")
decade_counts = class_df['Decade'].value_counts().sort_index()
for decade, count in decade_counts.items():
    pct = count / len(class_df) * 100
    print(f"  {decade}: {count} ({pct:.1f}%)")

print("\nImpact Tier Distribution:")
impact_counts = class_df['Impact_Tier'].value_counts()
for tier, count in impact_counts.items():
    pct = count / len(class_df) * 100
    print(f"  {tier}: {count} ({pct:.1f}%)")

print("\n" + "="*80)

# Create a summary statistics file
summary = {
    'total_publications': int(len(class_df)),
    'modeling_class_distribution': model_counts.to_dict(),
    'geographic_scale_distribution': scale_counts.to_dict(),
    'study_region_distribution': region_counts.head(15).to_dict(),
    'decade_distribution': decade_counts.to_dict(),
    'impact_tier_distribution': impact_counts.to_dict(),
    'year_range': {
        'earliest': int(class_df['Year'].min()) if class_df['Year'].min() != 'N/A' else 'N/A',
        'latest': int(class_df['Year'].max()) if class_df['Year'].max() != 'N/A' else 'N/A'
    },
    'total_citations': int(class_df['Citations'].sum()),
    'average_citations': float(class_df['Citations'].mean()),
    'median_citations': float(class_df['Citations'].median())
}

with open('/mnt/d/openalex/classification_summary.json', 'w') as f:
    json.dump(summary, f, indent=2)

print(f"\n✓ Summary statistics saved to: /mnt/d/openalex/classification_summary.json")
print("\n" + "="*80)
print("CLASSIFICATION COMPLETE")
print("="*80)
