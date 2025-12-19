# This is a sample Python script.
import streamlit as st
import pickle
import pandas as pd
import numpy as np
def recommend(movie):
    index = movies[movies['title'] == movie].index[0]
    movie_list = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])[1:6]
    recommended_movie_names = []

    for i in movie_list:
        recommended_movie_names.append(movies.iloc[i[0]].title)

    return recommended_movie_names

st.header('Movie Recommender System')
movies = pickle.load(open('C:/Users/sande/OneDrive/Desktop/predictive_project/movie_list.pkl','rb'))
similarity = pickle.load(open("C:/Users/sande/OneDrive/Desktop/predictive_project/similarity.pkl",'rb'))

movie_list = movies['title'].values
selected_movie = st.selectbox(
    "Type or select a movie from the dropdown",
    movie_list
)

if st.button('Show Recommendation'):
    recommendations = recommend(selected_movie)
    for i in recommendations:
        st.write(i)