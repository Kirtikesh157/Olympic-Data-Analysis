import numpy as np


def fetch_medal_tally(df, years, country):
    medal_df = df.drop_duplicates(
        subset=['Team','NOC','City','Games','Year','Sport','Event','Medal','region']
    )
    flag = 0
    
    if years == 'Overall' and country == 'Overall':
        temp_df = medal_df
    
    elif years == 'Overall' and country != 'Overall':
        flag = 1
        temp_df = medal_df[medal_df['region'] == country]
    
    elif years != 'Overall' and country == 'Overall':
        temp_df = medal_df[medal_df['Year'] == int(years)]   # ✅ corrected (temp_df, not temp_d)
    
    else:  # years != 'Overall' and country != 'Overall'
        temp_df = medal_df[(medal_df['Year'] == int(years)) & (medal_df['region'] == country)]  # ✅ dynamic
    
    # Grouping logic
    if flag == 1:
        x = temp_df.groupby('Year').sum()[['Gold','Silver','Bronze']].sort_values('Year').reset_index()
    else:
        x = temp_df.groupby('region').sum()[['Gold','Silver','Bronze']].sort_values('Gold', ascending=False).reset_index()
    
    x['total'] = x['Gold'] + x['Silver'] + x['Bronze']
    
    return x

    


def Medal_tally(df):
    medal_tally = df.drop_duplicates(subset=['Team','NOC','City','Games','Year','Sport','Event','Medal','region'])
    medal_tally=medal_tally.groupby('region')[['Gold','Silver','Bronze']] \
  .sum() \
  .sort_values('Gold', ascending=False) \
  .reset_index()
    medal_tally['Total']= medal_tally['Gold']+ medal_tally['Bronze'] + medal_tally['Silver']
    
    medal_tally['Gold'] = medal_tally['Gold'].astype(int)
    medal_tally['Silver'] = medal_tally['Silver'].astype(int)
    medal_tally['Bronze'] = medal_tally['Bronze'].astype(int)
    medal_tally['Total'] = medal_tally['Total'].astype(int)
    return medal_tally 
 
 
def Country_year(df):
  years = df['Year'].unique().tolist()
  years.sort()
  years.insert(0,'Overall')
  
  country = np.unique(df['region'].dropna().values).tolist()
  country.sort()
  country.insert(0,'Overall')
  
  return years,country 

def data_over_time(df,col):
    nation_over_time = df.drop_duplicates(['Year',col])['Year'].value_counts().reset_index().sort_values('Year')
    return nation_over_time

def most_succesfull(df,sport):
    temp_df = df.dropna(subset=['Medal'])

    if sport != 'Overall':
        temp_df = temp_df[temp_df['Sport']==sport] 

    x = temp_df['Name'].value_counts().reset_index().head(15).merge(df,left_on = 'Name',right_on = "Name",how = 'left')[['Name','Sport','count','region']].drop_duplicates('Name')
    x.rename(columns={'Count':'Medal'},inplace=True)
    return x



def year_wise_tally(df,country):
        temp_df = df.dropna(subset=['Medal'])
        temp_df.drop_duplicates(subset=['Team','NOC','Games','Year','City','Sport','Event','Medal'],inplace=True)

        new_df = temp_df[temp_df['region']== country]
        final_df =new_df.groupby('Year').count()['Medal'].reset_index()

        return final_df

def country_event_heatmap(df,country):
        temp_df = df.dropna(subset=['Medal'])
        temp_df.drop_duplicates(subset=['Team','NOC','Games','Year','City','Sport','Event','Medal'],inplace=True)

        new_df = temp_df[temp_df['region']== country]

        pt = new_df.pivot_table(index='Sport',columns='Year',values='Medal',aggfunc='count').fillna(0)

        return pt


def most_succesfull_country_wise(df,country):
    temp_df = df.dropna(subset=['Medal'])

    
    temp_df = temp_df[temp_df['region']==country] 

    x = temp_df['Name'].value_counts().reset_index().head(15).merge(df,left_on = 'Name',right_on = "Name",how = 'left')[['Name','Sport','count']].drop_duplicates('Name')
    x.rename(columns={'Count':'Medal'},inplace=True)
    return x