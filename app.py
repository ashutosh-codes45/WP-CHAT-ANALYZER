import streamlit as st 
import preprocess
from helper import fetch_info, most_active_users, word_cloud, most_common_words, most_common_emoji, monthly_timeline, daily_timeline, activities_days, activities_months, user_heatmap
import matplotlib.pyplot as plt 
import seaborn as sns
import matplotlib.ticker as ticker

st.sidebar.title("WhatsApp Chat Analyzer")
file = st.sidebar.file_uploader("Upload Text File(.txt) of a Chat")
if file : 
    bytes_data = file.getvalue()
    data = bytes_data.decode('utf-8')

    # Using preprocess to get the DataFrame :-
    
    df = preprocess.preprocessor(data)
    st.dataframe(df)

    # Dropdown (SelectBox) for selecting Analysis wrt :-

    users_list = df['user'].unique().tolist()
    users_list.remove('group_notification')
    users_list.sort()
    users_list.insert(0,'Overall')
    user = st.sidebar.selectbox('Select Analysis wrt :-', users_list)
    
    if st.sidebar.button("Show Analysis") :

        # Total Msgs, words, media shared wrt a specific user :-
        total_msgs,total_words, media_shared = fetch_info(user,df)
        col1, col2, col3= st.columns(3)

        with col1 : 
            st.header('Total Messages')
            st.title(total_msgs)
        
        with col2 :
            st.header('No. of Words')
            st.title(total_words)
        
        with col3 :
            st.header('Media Shared')
            st.title(media_shared)
        
        time_df = monthly_timeline(user, df)
        st.header('Monthly Timeline')

        fig, ax = plt.subplots()
        fig, ax = plt.subplots(figsize=(12, 5))
        ax.plot(time_df['month_year'], time_df['message'], color='green')

        ax.xaxis.set_major_locator(ticker.MaxNLocator(nbins=12))
        plt.xticks(rotation=45, ha='right')
        
        plt.xlabel('Month-Year')
        plt.ylabel('Messages')
        plt.title('Monthly Trend')
        st.pyplot(fig)

        date_only_df = daily_timeline(user, df)
        st.header('Daily Timeline')

        fig, ax = plt.subplots(figsize=(10,8))
        ax.plot(date_only_df.index, date_only_df.values, color='orange')
        ax.xaxis.set_major_locator(ticker.MaxNLocator(nbins=10))
        plt.xticks(rotation='vertical')
        plt.xlabel('Date')
        plt.ylabel('Messages')
        plt.title('Daily Trend')
        plt.tight_layout()
        st.pyplot(fig)

        st.title('Montly & Weekly Trends')
        st.header('Activity Map')

        months_active = activities_months(user,df)
        days_active = activities_days(user,df)
        col1, col2 = st.columns(2)

        with col1 :
           fig1, ax1 = plt.subplots()
           ax1.bar(months_active.index, months_active.values)
           plt.xticks(rotation=90)
           plt.xlabel('Months')
           plt.ylabel('Messages')
           plt.title('Monthly Trend')
           st.pyplot(fig1)

        with col2 :
           fig2, ax2 = plt.subplots()
           ax2.bar(days_active.index, days_active.values, color='red')
           plt.xticks(rotation=90)
           plt.xlabel('Day of the Week')
           plt.ylabel('Messages')
           plt.title('Weekly Trend')
           st.pyplot(fig2)

        # HeatMap for Activity wrt Day & Period :-
        heatmap_data = user_heatmap(user, df)
        fig, ax = plt.subplots()
        sns.heatmap(heatmap_data, ax=ax)
        st.pyplot(fig)


        # Top 10 Most Active Users :-
        if user == 'Overall' :
          col1, col2 = st.columns(2)

          x, new_df = most_active_users(df)
          fig, ax = plt.subplots()

          with col1 :
            st.header('10 Most Active Users') 
            ax.bar(x.index, x.values)
            plt.xticks(rotation='vertical')
            plt.xlabel('Users')
            plt.ylabel('Messages')
            st.pyplot(fig)

          with col2 :
             st.dataframe(new_df)

        # WordCloud for most used words :-
        st.header('WordCloud')
        wc_df = word_cloud(user, df)
        fig, ax = plt.subplots()
        ax.imshow(wc_df)
        ax.axis("off")
        st.pyplot(fig)

        # 10 Most Commonly Used Words in Chat :-
        st.header('10 Most Common Words')
        words_counter_df = most_common_words(user, df)
        fig, ax = plt.subplots()
        ax.barh(words_counter_df['word'], words_counter_df['frequency'])
        plt.xlabel('Frequency')
        plt.ylabel('Words')
        st.pyplot(fig)

        # Most Used Emojis :- 
        st.header('Most Used Emojis')
        most_used_emojis_df = most_common_emoji(user, df)
        st.dataframe(most_used_emojis_df)
        
        
             
            



            