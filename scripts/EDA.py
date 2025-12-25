import pandas as pd
import numpy as np

def prepare_campaign_columns(df):
    df = df.rename(columns={
        'acceptedcmp1': 'compaign1',
        'acceptedcmp2': 'compaign2',
        'acceptedcmp3': 'compaign3',
        'acceptedcmp4': 'compaign4',
        'acceptedcmp5': 'compaign5'})

    cmp_cols = ['compaign1', 'compaign2', 'compaign3', 'compaign4', 'compaign5']
    df[cmp_cols] = df[cmp_cols].replace({'Yes': 1, 'No': 0})

    return df, cmp_cols

def campaign_purchases(df, cmp_cols):
    return (
        df[cmp_cols]
        .sum()
        .reset_index()
        .rename(columns={'index': 'compaign', 0: 'total_purchases'})
        .sort_values(by='total_purchases', ascending=False))

def campaign_acceptance_distribution(df, cmp_cols):
    df['total_compaign_accepted'] = df[cmp_cols].sum(axis=1)
    
    return df['total_compaign_accepted'].value_counts().sort_index()

def buyer_type(df):
    counts = df['id'].value_counts()
    df['buyer_type'] = np.where(df['id'].map(counts) > 1,
                                'Repeat buyer', 'One-time buyer')
    
    return df

def web_conversion(df):
    df['web_conversion_rate'] = (
        df['numwebpurchases'] / df['numwebvisitsmonth']).replace([np.inf, -np.inf]).fillna(0)
    
    return df

def age_and_purchases(df):
    current_year = df['dt_customer'].dt.year.max()
    df['age'] = current_year - df['year_birth']
    df = df[(df['age'] >= 18) & (df['age'] <= 90)]

    df['total_purchases'] = (
        df['numwebpurchases']
        + df['numstorepurchases']
        + df['numcatalogpurchases'])

    bins = [10,20,30,40,50,60,70,80,90]
    labels = ['10–20','20–30','30–40','40–50','50–60','60–70','70–80','80–90']
    df['age_group'] = pd.cut(df['age'], bins=bins, labels=labels)

    age_purchases = df.groupby('age_group')['total_purchases'].mean()
    edu_purchases = (
        df.groupby('education')['total_purchases'].mean().sort_values(ascending=False))

    return df, age_purchases, edu_purchases
