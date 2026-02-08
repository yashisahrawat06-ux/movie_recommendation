import streamlit as st
import joblib
import requests

df=joblib.load('df.pkl')
vectors=joblib.load('vectors.pkl')
model=joblib.load('model.pkl')

#st.set_page_config(layout="wide")

st.title("Movie Recommendation System")

item=st.selectbox(label='Select a movie', options=df.name)


if  st.button("Recommend"):
    st.header("Here are Top 5 movie recommendations")
    index=df[df.name==item].index[0]
    test_vector=vectors[index]
    scores,indexes=model.kneighbors([test_vector],n_neighbors=6)
    rows=df.iloc[indexes[0][1:]]
    cols=st.columns(5)
    i=0
    for n,mid in zip(rows.name.values,rows.movie_id.values):
        url= f"http://www.omdbapi.com/?i={mid}&apikey=1f53ed20"
        resp=requests.get(url)
        purl=resp.json()['Poster']
        with cols[i]:
            st.text(n)
            if purl!='N/A' or purl=='' or purl==None:
                st.image(purl)
            else:
                st.image("not_available.webp")
        i+=1
