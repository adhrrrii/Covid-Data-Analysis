import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Title
st.title("🌍 Global COVID-19 Dashboard")

# Load data
df = pd.read_csv("country_wise_latest.csv")

# Show data
st.subheader("Dataset Preview")
st.write(df.head())

top = df.sort_values('Confirmed', ascending=False).head(10)

fig, ax = plt.subplots()
ax.bar(top['Country/Region'], top['Confirmed'])
plt.xticks(rotation=45)

st.subheader("Top 10 Countries by Cases")
st.pyplot(fig)

st.write("🧠 Insight: Cases are highly concentrated in a few countries.")



region = st.selectbox("Select WHO Region", df['WHO Region'].unique())

filtered = df[df['WHO Region'] == region]

st.write(filtered)



growth = df.sort_values('1 week % increase', ascending=False).head(10)

fig2, ax2 = plt.subplots()
ax2.bar(growth['Country/Region'], growth['1 week % increase'])
plt.xticks(rotation=45)

st.subheader("Top Growth Countries")
st.pyplot(fig2)

st.write("🧠 Insight: Some countries show rapid growth, indicating emerging hotspots.")