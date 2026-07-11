import pandas as pd 
import re 

def preprocessor(data) : 
    pattern = r'(\d{1,2}/\d{1,2}/\d{2},\s\d{1,2}:\d{2}\s(?:am|pm))\s-\s'

    parts = re.split(pattern, data, flags=re.IGNORECASE)[1:]

    # Separate dates and messages
    dates = parts[::2]
    messages = parts[1::2]

    df = pd.DataFrame({
     "message": messages,
     "date": dates
    }) 

    # Separate the Username and the Msgs :-
    users = []
    messages = []

    for message in df['message']:
        entry = re.split(r'([\w\W]+?):\s', message)
        if entry[1:]: # username
           users.append(entry[1])
           messages.append(entry[2])
        else: # for a system msg
           users.append('group_notification')
           messages.append(entry[0])

    df['user'] = users
    df['message'] = messages
    df = df[['date','user','message']]

     # Separate the date as year, month, date :-

    df['date'] = pd.to_datetime(df['date'], format='%d/%m/%y, %I:%M %p')
    df['year'] = df['date'].dt.year
    df['month'] = df['date'].dt.month_name()
    df['month_num'] = df['date'].dt.month
    df['day_name'] = df['date'].dt.day_name()
    df['day'] = df['date'].dt.day
    df['hour'] = df['date'].dt.hour
    df['minutes'] = df['date'].dt.minute

    period = []
    for hour in df[['day_name', 'hour']]['hour'] :
         if hour == 23 :
           period.append(str(hour)+ '-' + str('00'))
         elif hour == 0 :
           period.append(str('00') + '-' +  str(hour+1))
         else :
           period.append(str(hour) + '-' + str(hour+1))

    df['period'] = period

    return df 