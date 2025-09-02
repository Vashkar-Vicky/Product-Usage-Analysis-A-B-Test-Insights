import pandas as pd
from scipy.stats import chi2_contingency

# Load data
user_activity = pd.read_csv('data/user_activity.csv')

# Automated reporting: DAU
user_activity['login_time'] = pd.to_datetime(user_activity['login_time'])
dau = user_activity.groupby(user_activity['login_time'].dt.date)['user_id'].nunique()
print('Daily Active Users (DAU):')
print(dau)

# Feature usage
feature_usage = user_activity['feature_used'].value_counts()
print('\nFeature Usage:')
print(feature_usage)

# Conversion rate by experiment group
conversion_rate = user_activity.groupby('experiment_group')['conversion'].mean()
print('\nConversion Rate by Experiment Group:')
print(conversion_rate)

# A/B test significance (Chi-square test)
contingency = pd.crosstab(user_activity['experiment_group'], user_activity['conversion'])
chi2, p, _, _ = chi2_contingency(contingency)
print(f'\nA/B Test Chi-square p-value: {p}')
if p < 0.05:
    print('Statistically significant difference between groups.')
else:
    print('No statistically significant difference between groups.')

# AI-powered insight: Recommend feature improvement
if conversion_rate['A'] > conversion_rate['B']:
    print('\nRecommendation: Group A feature leads to higher conversion. Consider rolling out to all users.')
else:
    print('\nRecommendation: No clear winner. Further testing needed.')
