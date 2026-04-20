
import streamlit as st 
import pandas as pd 
import matplotlib.pyplot as plt 
import matplotlib.dates as mdates


st.title("Brooklyn Bridge Pedestrian Analysis")
st.subheader('Exploring traffic patterns from 2017 to 2018')
df = pd.read_csv('brooklyn_bridge_pedestrians.csv')
df['hour_beginning'] = pd.to_datetime(df['hour_beginning'])
df.set_index('hour_beginning', inplace = True)

view = st.radio('Traffic volume', ('Hourly','Daily','Weekly'))
if view == 'Daily':
    df_filtered = df.resample('D').sum()
elif view == 'Weekly':
    df_filtered= df.resample('W').sum()
else:
    df_filtered= df# original (Hourly)

col1, col2 = st.columns(2)
total_pedestrians = df_filtered['pedestrians'].sum()
avg_pedestrians = df_filtered['pedestrians'].mean()
col1.metric('Total pedestrians',f'{total_pedestrians:,}')
col2.metric('Avg per period', f'{int(avg_pedestrians)}')

fig, ax = plt.subplots()

ax.plot(df_filtered.index, df_filtered['pedestrians'])
ax.set_xlabel('Date')
ax.xaxis.set_major_formatter(mdates.DateFormatter('%m-%y'))
ax.set_ylabel(f'Pedestrians ({view.lower()})')
st.pyplot(fig)

