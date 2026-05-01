import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st
import altair as alt

st.title("Zomato Analysis")
st.write("**This is a simple analysis of the Zomato dataset. It is a dataset of Zomato restaurants in India.**")
df = pd.read_csv("Zomato-data-.csv")

st.write("The dataset has the following columns:")
st.dataframe(df.head(5))
    # convert rate (4/5) to float
df['rate'] = df['rate'].str.extract('(\d+\.\d+)').astype(float)

    # create a new column with the rate in float
df['rate_float'] = df['rate'].astype(float)

st.write("Normalized rate type by removing the '/' and converting to float:")
st.dataframe(df.head(5))

    # create a bar chart of the top 10 restaurants by votes
st.write("**Top 10 restaurants by votes:**")
top_10_restaurants = df.sort_values(by='votes', ascending=False).head(10)
st.bar_chart(top_10_restaurants, x='name', y='votes')

# rating distribution using altair
st.write("**Rating distribution:**")
st.altair_chart(alt.Chart(df).mark_bar().encode(x='rate', y='count()'))

st.write("**Rating distribution by type of restaurant:**")
st.altair_chart(alt.Chart(df).mark_bar().encode(x='rate', y='count()', color='listed_in(type)'))


# Couple cost for two people vs count
st.write("**Couple cost for two people vs count:**")
# mark the bar with the highest count with a red color
cost_for_two = alt.Chart(df).mark_bar().encode(x='approx_cost(for two people)', y='count()')


st.write("**Count of restaurants by type:**")
st.write("***Most restaurents are in Dining category***")
sns.countplot(x="listed_in(type)", data=df,)
plt.xlabel("Type of restaurant  ")
plt.ylabel("Count")
plt.title("Count of restaurants by type")
st.pyplot(plt,)

st.write("**Votes versus type of restaurant:**")
    # votes versus type of restaurant
sns.barplot(x="listed_in(type)", y="votes", data=df)
plt.xlabel("Type of restaurant")
plt.ylabel("Votes")
plt.title("Votes versus type of restaurant")
st.pyplot(plt)






