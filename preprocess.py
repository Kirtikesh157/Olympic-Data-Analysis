import pandas as pd


# df=pd.read_csv(r'C:\Users\krupe\OneDrive\Desktop\Matplotlib&Sebprn.py\Olympic_dataset\athlete_events.csv')
# rg= pd.read_csv(r'C:\Users\krupe\OneDrive\Desktop\Matplotlib&Sebprn.py\Olympic_dataset\noc_regions.csv')

def preprocessor(df,rg):
    df_summer = df[df['Season'] == 'Summer']
    df_merged = df_summer.merge(rg, on='NOC', how='left')
    df_merged.drop_duplicates(inplace=True)
    df_merged.reset_index(drop=True, inplace=True)
    
    # Fill missing Medal values
    df_merged['Medal'] = df_merged['Medal'].fillna('None')
    
    # One-hot encoding
    dummies = pd.get_dummies(df_merged['Medal']).astype(int)
    df_final = pd.concat([df_merged, dummies], axis=1)
    
    return df_final 

