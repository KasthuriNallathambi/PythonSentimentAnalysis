import glob
from nltk.sentiment import SentimentIntensityAnalyzer
import plotly.express as px
import streamlit as st

list_paths = glob.glob("diary/*.txt")
analyzer = SentimentIntensityAnalyzer()
list_sentiment ={}
list_date=[]
pos=[]
neg =[]

for path in list_paths:
    with open(f"{path}", "r") as f:
        content = f.read()
        score = analyzer.polarity_scores(content)
        list_sentiment[path[-14:-4]]=path[-14:-4]
        list_date.append(path[-14:-4])
        pos.append(score['pos'])
        neg.append(score['neg'])

st.title("Diary Tone")
st.write("Postivity")
pos_plot =px.line(x=list_date,y=pos,labels={"x":"Date","y":"score"})
st.plotly_chart(pos_plot)
st.write("Negativity")
neg_plot =px.line(x=list_date,y=neg,labels={"x":"Date","y":"score"})
st.plotly_chart(neg_plot)

