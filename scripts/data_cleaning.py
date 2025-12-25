import pandas as pd
import numpy as np

def run_data_cleaning(df):
    '''
    This function clean the dataset and give the processed version of it.
    '''

    df['income'] = df['income'].fillna(df['income'].mean())

    df['income'] = df['income'].astype(int)

    df = df.drop(columns=['z_costcontact', 'z_revenue'])

    education_rename_map = {'2n Cycle': 'Unknown',
                    'Basic': 'Primary School'}

    marital_rename_map = {'Alone': 'Single',
                        'Absurd': 'Unknown',
                        'YOLO': 'Unknown'}

    df['education'] = df['education'].replace(education_rename_map)
    df['marital_status'] = df['marital_status'].replace(marital_rename_map)

    df['dt_customer'] = pd.to_datetime(df['dt_customer'], dayfirst=True)

    df = df.sort_values(by='id', ignore_index=True)

    obj_cols = df.select_dtypes(include='object').columns
    df[obj_cols] = df[obj_cols].apply(lambda col: col.str.strip())

    return df
