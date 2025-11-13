import pickle
import streamlit as st
import requests
import time
import os


# def fetch_poster(movie_id):
#     url = "https://api.themoviedb.org/3/movie/{}?api_key=a66ead16440705a8d89b43826f85fa65&language=en-US".format(movie_id)
#     data = requests.get(url)
#     data = data.json()
#     poster_path = data['poster_path']
#     full_path = "https://image.tmdb.org/t/p/w500/" + poster_path
#     return full_path


def fetch_poster(movie_id):
    # api_key = "a66ead16440705a8d89b43826f85fa65"  # make sure this is valid
    
    api_key = os.getenv("API_KEY")

    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={api_key}&language=en-US"

    for attempt in range(5):  # retry up to 5 times
        try:
            response = requests.get(url, timeout=5)
            response.raise_for_status()
            data = response.json()
            poster_path = data.get("poster_path")
            if poster_path:
                return "https://image.tmdb.org/t/p/w500" + poster_path
            else:
                return "https://via.placeholder.com/500x750?text=No+Poster"
        except (requests.ConnectionError, requests.Timeout) as e:
            print(f"Attempt {attempt + 1}: Connection failed, retrying in 2s... ({e})")
            time.sleep(2)
        except requests.RequestException as e:
            print(f"Error fetching data: {e}")
            break

    # if all attempts fail
    return "https://via.placeholder.com/500x750?text=Error"


def recommend(movie):
    index = movies[movies['title'] == movie].index[0]
    
    distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])
    recommended_movie_names = []
    recommended_movie_posters = []
    for i in distances[1:6]:
        # fetch the movie poster
        movie_id = movies.iloc[i[0]].movie_id
        recommended_movie_posters.append(fetch_poster(movie_id))
        recommended_movie_names.append(movies.iloc[i[0]].title)
        # time.sleep(0.5)

    return recommended_movie_names,recommended_movie_posters


movies = pickle.load(open('model/movie_list.pkl','rb'))
similarity = pickle.load(open('model/similarity.pkl','rb'))

st.markdown("<h1 style='color:#FF5733;'>MovieMind</h1>", unsafe_allow_html=True)
st.markdown("<h3 style='color:blue;'>Movie Recommendation System</h1>", unsafe_allow_html=True)

movie_list = movies['title'].values

selected_movie = st.selectbox(
    "Type or select a movie from the dropdown",
    movie_list
)

if st.button('Show Recommendation'):
    message = st.empty()
    message.text("Please wait a while, we are searching for movies.....")

    recommended_movie_names,recommended_movie_posters = recommend(selected_movie)

    message.empty()

    col1, col2, col3, col4, col5 = st.columns(5)
    with col1:
        st.text(recommended_movie_names[0])
        st.image(recommended_movie_posters[0])
    with col2:
        st.text(recommended_movie_names[1])
        st.image(recommended_movie_posters[1])

    with col3:
        st.text(recommended_movie_names[2])
        st.image(recommended_movie_posters[2])
    with col4:
        st.text(recommended_movie_names[3])
        st.image(recommended_movie_posters[3])
    with col5:
        st.text(recommended_movie_names[4])
        st.image(recommended_movie_posters[4])




