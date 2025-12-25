import pandas as pd
import numpy as np
from data_cleaning import run_data_cleaning
from memory_optimization import memory_optimizer
from EDA import (
    prepare_campaign_columns,
    campaign_purchases,
    campaign_acceptance_distribution,
    buyer_type,
    web_conversion,
    age_and_purchases)
from visualization import (
    plot_campaign_purchases,
    plot_campaign_acceptance,
    plot_web_behavior,
    plot_age_education)

df = pd.read_csv("Marketing_compaign_analysis\data\marketing_compaign.csv",
                 sep='\t')

'Checking the dataset'

#Understanding the structure of the data
# print(df.head(30))
# print(df.info())

#Converting columns names to lowercase so it will easy to access them
df.columns = df.columns.str.lower()

'Data Cleaning'

df = run_data_cleaning(df)

'Memory Optimization'

df = memory_optimizer(df)

'EDA'

OUTPUT_DIR = "Marketing_compaign_analysis\eda_figures"
df, cmp_cols = prepare_campaign_columns(df)

campaign_df = campaign_purchases(df, cmp_cols)
acceptance_dist = campaign_acceptance_distribution(df, cmp_cols)

df = buyer_type(df)
df = web_conversion(df)

df, age_purchases, edu_purchases = age_and_purchases(df)

'Visualization'

plot_campaign_purchases(campaign_df, OUTPUT_DIR)
plot_campaign_acceptance(acceptance_dist, OUTPUT_DIR)
plot_web_behavior(df, OUTPUT_DIR)
plot_age_education(age_purchases, edu_purchases, OUTPUT_DIR)

'Save output'

df.to_csv("Marketing_compaign_analysis\data\marketing_compaign.csv", index=False)





