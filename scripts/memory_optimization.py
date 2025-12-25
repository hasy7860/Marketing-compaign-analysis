import pandas as pd

def memory_optimizer(df):
    """
    This function will downcast the datatype, and make it memory
    efficient.
    """
    
    for col in df.columns:
        if df[col].dtype == 'int64':
            df[col] = pd.to_numeric(df[col], downcast='integer', errors='coerce')
        
        elif df[col].dtype == 'object':
            df[col] = df[col].astype('category')

        elif df[col].dtype == 'float64':
            df[col] = pd.to_numeric(df[col], downcast='float', errors='coerce')

    return df
