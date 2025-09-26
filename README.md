The project works by analyzing the key features of a movie—such as its genre, director, cast, and plot overview. It combines all this information into a set of descriptive "tags" for each film.

When a user selects a movie they like, your system uses a mathematical method called cosine similarity to find the five other movies in the dataset with the most similar tags.

Finally, it presents these recommendations in a user-friendly web application built with Streamlit, showing the movie titles and fetching their posters from The Movie Database (TMDb) API to display them visually.
