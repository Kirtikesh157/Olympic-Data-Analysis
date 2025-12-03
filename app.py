import streamlit as st
import pandas as pd
import preprocess as preprocess, helper as helper
import matplotlib.pyplot as plt
import plotly.express as px
import plotly.figure_factory as ff
import seaborn as sns



# ---- Custom Background CSS ----
page_bg = """
<style>
[data-testid="stAppViewContainer"] {
    background-color: #49625b !important;
    background-attachment: fixed;
}



</style>
"""

sidebar_style = """
<style>
[data-testid="stSidebar"] {
    background-color: #636463 !important;
}

[data-testid="stSidebar"] * {
    color: white !important;
}
</style>
"""

st.markdown(sidebar_style, unsafe_allow_html=True)



st.markdown(page_bg, unsafe_allow_html=True)


st.markdown(
    "<h1 style='text-align: center; color: #f5fefb; font-size: 50px;'> Olympic Data Analysis 🏅</h1>",
    unsafe_allow_html=True
)
# 🏁 Set page title, icon, and layout
st.set_page_config(
    page_title="Olympic Dashboard",  # Tab title
    page_icon="🎯",                        
    layout="wide"
)

# Load data
df = pd.read_csv('athlete_events.csv')
rg = pd.read_csv('noc_regions.csv')

# Preprocess data (only Summer)
df = preprocess.preprocessor(df, rg)

# Sidebar menu
st.sidebar.image('olympic.png')
user_menu = st.sidebar.radio(
    'Select an option',
    ('Data', 'Medal Tally', 'Overall Analysis', 'Country-wise Analysis', 'Athlete-wise Analysis')
)

# --- Page Logic ---

# 1️⃣ Default: Show only Summer Dataset
if user_menu == 'Data':
    st.header(" Olympics Dataset")
    st.dataframe(df)

# 2️⃣ Medal Tally Section
elif user_menu == 'Medal Tally':
    st.header(" Medal Tally Analysis")
    years, country = helper.Country_year(df)

    selected_year = st.sidebar.selectbox('Select Year', years)
    selected_country = st.sidebar.selectbox('Select Country', country)

    medal_tally = helper.fetch_medal_tally(df, selected_year, selected_country)

    if medal_tally.empty:
        st.warning("No data available for this selection.")
    else:
        st.subheader(f"Results for {selected_country} - {selected_year}")
        st.dataframe(medal_tally)


if user_menu =='Overall Analysis':
    edtions  = df['Year'].unique().shape[0]-1
    cities   = df['City'].unique().shape[0]
    sports   = df['Sport'].unique().shape[0]
    events   = df['Event'].unique().shape[0]
    athletes = df['Name'].unique().shape[0]
    nations  = df['region'].unique().shape[0]
    
    st.title('Top Statistics')
    col1,col2,col3 = st.columns(3)
    with col1:
        st.header('Editions')
        st.title(edtions)
        
    with col2:
        st.header('Hosts')
        st.title(sports)
    with col3:
        st.header('Sports')
        st.title(sports)
        
    
    col1,col2,col3 = st.columns(3)
    with col1:
        st.header('Events')
        st.title(events)
        
    with col2:
        st.header('Nations')
        st.title(nations)
    with col3:
        st.header('Athletes')
        st.title(athletes)
        
    nation_over_time = helper.data_over_time(df,'region')
    fig = px.line(nation_over_time,x='Year',y='count')
    st.title('- Participating Nation over the year')
    st.plotly_chart(fig)

    events_over_time = helper.data_over_time(df,'Event')
    fig = px.line(events_over_time,x='Year',y='count')
    st.title('- Events over the year')
    st.plotly_chart(fig)

    athletes_over_time = helper.data_over_time(df,'Name')
    fig = px.line(athletes_over_time,x='Year',y='count')
    st.title('- Athlets over the year')
    st.plotly_chart(fig)  


    st.title('Number of Events time (Every sport)')
    fig,ax = plt.subplots(figsize = (20,20))
    x = df.drop_duplicates(['Year','Sport','Event'])
    ax = sns.heatmap(x.pivot_table(index='Sport',columns='Year',values='Event',aggfunc='count').fillna(0).astype('int'),annot=True)
    st.pyplot(fig)

    st.pyplot(fig)
    st.title('-Most succesull Athlete ')
    sport_list = df['Sport'].unique().tolist()
    sport_list.sort()
    sport_list.insert(0,'Overall')

    selcted_sport = st.selectbox('Select a Sport ',sport_list)
    x = helper.most_succesfull(df,selcted_sport)
    st.table(x)  
    

if user_menu == 'Country-wise Analysis':
    st.title('Country wise analysis')

    country_list = df['region'].dropna().unique().tolist()
    country_list.sort()

    selected_country = st.selectbox('select a country ',country_list)

    country_df  = helper.year_wise_tally(df,selected_country)
    fig = px.line(country_df,x='Year',y='Medal')
    st.title(selected_country + ' Medal Tally Over the year')
    st.plotly_chart(fig)


    st.title(selected_country + 'Excels in the follow ') 
    pt = helper.country_event_heatmap(df,selected_country)
    fig,ax = plt.subplots(figsize = (20,20))
    ax = sns.heatmap(pt,annot=True)
    st.pyplot(fig)


    st.title('Top 10 athlets in ' + selected_country)
    top10_df = helper.most_succesfull_country_wise(df,selected_country)
    st.table(top10_df)


if user_menu == 'Athlete-wise Analysis':

    import matplotlib.pyplot as plt
    import seaborn as sns

    athlete_df = df.drop_duplicates(subset=['Name','region'])
    x1 = athlete_df['Age'].dropna()
    x2 = athlete_df[athlete_df['Medal']=='Gold']['Age'].dropna()    
    x3 = athlete_df[athlete_df['Medal']=='Silver']['Age'].dropna()    
    x4 = athlete_df[athlete_df['Medal']=='Bronze']['Age'].dropna()    
    
    st.title('Distribution of Age')

    # ---------- Plot 1: Age Distribution ----------
    fig, ax = plt.subplots(figsize=(10,6))
    sns.kdeplot(x1, label="Overall Age", linewidth=2, ax=ax)
    sns.kdeplot(x2, label="Gold Medalist", linewidth=2, ax=ax)
    sns.kdeplot(x3, label="Silver Medalist", linewidth=2, ax=ax)
    sns.kdeplot(x4, label="Bronze Medalist", linewidth=2, ax=ax)

    ax.set_xlabel("Age")
    ax.set_ylabel("Density")
    ax.legend()
    st.pyplot(fig)

    # ---------- Plot 2: Sport-wise Gold Medal Age Distribution ----------
    x = []
    name = []
    famous_sports = ['Basketball', 'Judo', 'Football', 'Tug-Of-War', 'Athletics',
                     'Swimming', 'Badminton', 'Sailing', 'Gymnastics',
                     'Art Competitions', 'Handball', 'Weightlifting', 'Wrestling',
                     'Water Polo', 'Hockey', 'Rowing', 'Fencing',
                     'Shooting', 'Boxing', 'Taekwondo', 'Cycling', 'Diving', 'Canoeing',
                     'Tennis', 'Golf', 'Softball', 'Archery',
                     'Volleyball', 'Synchronized Swimming', 'Table Tennis', 'Baseball',
                     'Rhythmic Gymnastics', 'Rugby Sevens',
                     'Beach Volleyball', 'Triathlon', 'Rugby', 'Polo', 'Ice Hockey']

    st.title('Distribution of Age wrt Sports (Gold Medalist)')

    fig2, ax2 = plt.subplots(figsize=(12,7))

    for sport in famous_sports:
        temp_df = athlete_df[athlete_df['Sport'] == sport]
        ages = temp_df[temp_df['Medal'] == 'Gold']['Age'].dropna()
        if len(ages) > 0:   # avoid empty plots
            sns.kdeplot(ages, label=sport, linewidth=1, ax=ax2)

    ax2.set_xlabel("Age")
    ax2.set_ylabel("Density")
    ax2.legend(loc='upper right', fontsize='small', ncol=2)
    st.pyplot(fig2)


# ==============================================================================================================================================