# Marketing A/B Testing Analysis: Ad Effectiveness and Statistical Significance

## What this is
A hypothesis test on a real marketing experiment (~588,000 users) comparing
conversion rates between users shown ads vs. a neutral public service
announcement, validating the result with a chi-square test of independence rather than
relying on the raw rate difference alone.

## Data source
"Marketing A/B Testing" — Kaggle (faviovaz)

## Methodology note
Null hypothesis(H0): there is no difference in the conversion rate
                    between the ads and the psa groups ('conversion' is independent of 'test group')
Alternative hypothesis(H1): the conversion rate of the ads group
                            is higher than that of the psa group ('conversion' is dependent on 'test group')
Significance level (α)= 5% = 0.05
If p-value <= α (0.05) — we reject the null hypothesis

## Note on group sizes
The experiment's groups are highly imbalanced (~96% ad, ~4% psa). This
reflects how the original experiment was actually run, not necessarily a data issue.
Chi-square test of independence handles unequal group sizes without requiring correction, unlike
some other tests, so this doesn't invalidate the result.

## Tools
Excel (Power Query inspection, pivot table) → Python/pandas + scipy.stats
(data cleaning, hypothesis testing) → MySQL (further analysis) → Power BI (dashboard)

## Key findings
- With a p-value of < 0.05, we rejected the null hypothesis: the ad group's conversion rate is significantly higher than the PSA group's, a lift of 42.46%.
- Ads conversion rate was 2.55% and PSA conversion rate was 1.79%.
- More ad exposure typically led to more conversion, except the transition from high (101-250) to very high (250+) ad exposure which
witnessed a dip in the conversion rate, presumably due to ad fatigue, causing diminishing returns to ad exposure.
- Monday caught the highest conversion rate, followed by Tuesday, while weekend generally lagged behind, probably because of lower purchase intent as users usually casually browse through on weekends, or the timing of the ad exposure. Further analysis of user segments and traffic characteristics could help identify the underlying drivers.
- Hourly analysis of ad exposure indicates that ads are shown predominantly during the afternoon and evening, potentially reflecting higher user activity after typical school and working hours. This suggests an opportunity to optimize ad delivery around periods of increased user engagement.

## Recommendations / Business Implications
- Prioritize the Ad Group: The statistically significant improvement supports prioritizing the ad treatment over PSA, subject to campaign costs and business objectives.
- Investigate optimal exposure levels: Evaluate whether higher-performing exposure levels can be targeted without increasing ad frequency excessively, as the decline in conversion from high to very high exposure may indicate potential ad fatigue and diminishing returns from additional exposure.
- Optimize campaign timing: Focus on increased campaign activity around higher-performing days, while continuing to monitor conversion and user response.

- ## Dashboard
[Dashboard](https://github.com/Samadrita-2002/Marketing-AB-Testing-Analysis/blob/main/Dashboard.png)

## Files
- The cleaned dataset could not be uploaded due to its large file size
- [Python: data cleaning, hypothesis testing](https://github.com/Samadrita-2002/Marketing-AB-Testing-Analysis/blob/main/marketing_ab_testing.py)
- [SQL: analysis queries](https://github.com/Samadrita-2002/Marketing-AB-Testing-Analysis/blob/main/ab_testing_queries.sql)
- [Queries outputs and pivot table](https://github.com/Samadrita-2002/Marketing-AB-Testing-Analysis/blob/main/SQL%20query%20results_pivot%20tables.xlsx)
- [Power BI file](https://github.com/Samadrita-2002/Marketing-AB-Testing-Analysis/blob/main/Market_AB_Testing_Dashboard.pdf)
