import pandas as pd

df = pd.read_csv("marketing_AB.csv")
print(df.head(10))

#Finding and dropping the Unnamed columns

columns_to_drop = []

for c in df.columns:
    if "Unnamed" in c:
        columns_to_drop.append(c)

df = df.drop(columns=columns_to_drop)

#Standardizing column names

df.columns = df.columns.str.replace(" ", "_")

#Converting boolean to 0/1 for easy aggregation

df['converted'] = df["converted"].astype(int)

print(df['test_group'].value_counts())
print(df.head(10))

#We want to find out if conversion rate depends on
# which group a person was assigned to, i.e., whether the treatments
# have a statistically significant relation with the conversion rate.

#Now we write the hypotheses accordingly

# Null hypothesis(H0): there is no difference in the conversion rate
#                     between the ads and the psa groups ('conversion' is independent of 'test group')
# Alternative hypothesis(H1): the conversion rate of the ads group
#                             is higher than that of the psa group ('conversion' is dependent on 'test group')
# Significance level (α)= 5% = 0.05
# If p-value <= α (0.05) — we reject the null hypothesis

# Now, since we have two categorical variables, 'test group' and 'converted',
# we wanna check the relationship between,
# the test we'll use is Chi-square test of independence.
# This test compares the observed counts with the counts we'd
# expect to see (expected counts) if the two categorical variables were completely unrelated.
# To perform this test, we first need to create a contingency table,
# with the test groups in rows, and the counts of 'converted' and 'not converted' in columns.

from scipy.stats import chi2_contingency

contingency = pd.crosstab(df["test_group"], df["converted"])
print(contingency)

# converted   Not Converted   Converted
# test_group               
# ad                 550154      14423
# psa                 23104        420

chi2, p_value, dof, expected = chi2_contingency(contingency)

#Here we are asking python to calculate the abovementioned data from the contingency table

print(f"Chi_square-statistic: {chi2:.2f}")  #because we want only up to two decimal points
print(f"p-value: {p_value:.6f}")  #we're keeping p-value upto 6 decimal points so as not to hide any useful info

#Now we want the actual test result printed

if p_value <= 0.05:
    print("Null hypothesis was rejected. There is a statistically significant" \
    " relationship between test group and conversion, i.e., the conversion rates for the ads group" \
    " was higher than the psa group")
else:
    print("We failed to reject the null hypothesis. There is no statistically significant" \
    " relationship between test group and conversion, i.e., the conversion rates for both" \
    " groups ads and psa are the same")

# Chi_square-statistic: 54.01
# p-value: 0.000000

#So we find that null hypothesis is rejected.
# There is a statistically significant relationship between 
# test group and conversion, i.e., the conversion rates 
# for the ads group was higher than the psa group
# (which is consistent with the initial check we did
# using pivot table in Excel).

# Now to find out by how much the conversion rates between
# the two groups differ:

conversion_rates = df.groupby('test_group')['converted'].mean()*100

ads_conversion_rate = round(conversion_rates['ad'], 2)
psa_conversion_rate = round(conversion_rates['psa'], 2)
relative_difference = round(((ads_conversion_rate-psa_conversion_rate)/psa_conversion_rate)*100, 2)
print(f"Ads Conversion Rate: {ads_conversion_rate}%")
print(f"PSA Conversion Rate: {psa_conversion_rate}%")
print(f"Relative difference: {relative_difference}%")

# Ads Conversion Rate: 2.55%
# PSA Conversion Rate: 1.79%
# Relative difference: 42.46%

# Now to find out if ad exposure matters:

df['ad_exposure'] = pd.cut(df['total_ads'],
bins = [0, 50, 100, 250, float('inf')],
labels = ['low exposure(1-50)', 'medium exposure(51-100)', 'high exposure(101-250)', 'very high exposure(250+)'])

exposure_conversion = round(df.groupby('ad_exposure')['converted'].mean()*100, 2)
print(exposure_conversion)

# low exposure(1-50)           1.10
# medium exposure(51-100)     11.40
# high exposure(101-250)      17.08
# very high exposure(250+)    15.96

df.to_csv("cleaned_dataset.csv", index=False)

from sqlalchemy import create_engine
engine = create_engine('mysql+pymysql://root:password@localhost/market_ab_testing_queries')
df.to_sql('ab_test', engine, if_exists='replace', index=False)
