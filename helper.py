from wordcloud import WordCloud
from collections import Counter
import emoji
import pandas as pd 

def fetch_info(user,df) :
    if user == 'Overall' :
        words = []
        messages = df['message']
        for message in messages :
            words.extend(message.split())
        media_shared = df[df['message'] == '<Media omitted>\n'].shape[0]
        return df.shape[0], len(words), media_shared

    

    else :
        words = []
        messages = df[df['user'] == user]['message']
        for message in messages :
            words.extend(message.split())
        media_shared = df[(df['user'] == user) & (df['message'] == '<Media omitted>\n')].shape[0]
        return df[df['user'] == user].shape[0], len(words), media_shared
    
def most_active_users(df) :
    
    # Top 10 Most Active Users :-
    x = df['user'].value_counts().head(10)
    new_df = round((df['user'].value_counts()/df.shape[0])*100,2).reset_index().rename(columns={'percentage': 'user', 'count': 'percentage'})
    return x, new_df

def clean_df(df) :
    # remove 'group notification', 'this message was deleted', '<Media omitted>\n'
    temp = df[df['message'] != 'group message']
    temp = temp[temp['message'] != 'this message was deleted']
    temp = temp[temp['message'] != '<Media omitted>\n']
    df = temp 
    return df

def word_cloud(user,df) :

    df = clean_df(df)
    
    if user != 'Overall' :
        df = df[df['user'] == user]

    wc = WordCloud(width=500, height=500, background_color='white',)
    wc_df = wc.generate(df['message'].str.cat(sep=' '))

    return wc_df
    
def most_common_words(user, df) :
    # removing system msgs :-
    df = clean_df(df)

    if user != 'Overall' : 
        df = df[df['user'] == user]

    
    words = []
    for message in df['message'] :
        for word in message.lower().split() :
            words.append(word)
    most_common_words_df = Counter(words).most_common(10) # list of tuples -> [('word', freq)]
    words_counter_df = pd.DataFrame(most_common_words_df, columns=['word', 'frequency'])
    return words_counter_df

def most_common_emoji(user,df) :
    df = clean_df(df)

    if user != 'Overall' :
        df = df[df['user'] == user]

    emojis = []
    for message in df['message'] :
        for c in message :
            if emoji.is_emoji(c) :
                emojis.append(c)
    most_used_emojis = Counter(emojis).most_common(len(emojis))       
    most_used_emojis_df = pd.DataFrame(most_used_emojis, columns=['emoji', 'frequency'])
    return most_used_emojis_df

def monthly_timeline(user, df) :
    if user != 'Overall' :
        df = df[df['user'] == user]

    time_df = df.groupby(['year', 'month_num', 'month']).count()['message'].reset_index()
    # merge year and date together :-
    time_df['month_year'] = time_df['month'].astype(str) + '-' + time_df['year'].astype(str)
    return time_df

def daily_timeline(user,df) :
    if user != 'Overall' :
        df = df[df['user'] == user]
    
    date_only_df = df.groupby(df['date'].dt.date).size()
    return date_only_df

def activities_days(user, df) :
    if user != 'Overall' :
        df = df[df['user'] == user]
    
    days_active = df['day_name'].value_counts()

    return days_active

def activities_months(user, df) :
    if user != 'Overall' :
        df = df[df['user'] == user]
    
    months_active = df['month'].value_counts()

    return months_active

def user_heatmap(user, df) :
    if user != 'Overall' :
        df = df[df['user'] == user]
    
    user_heatmap = df.pivot_table(index='day_name', columns='period', values='message', aggfunc='count').fillna(0)
    return user_heatmap

