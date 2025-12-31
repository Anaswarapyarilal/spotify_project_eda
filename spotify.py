""" Exploratory Data Analysis of Spotify Songs Dataset 
   This project focuses on analyzing a Spotify songs dataset to understand the characteristics of 
   music such as popularity, danceability, energy, tempo, and mood. 
   The aim is to explore patterns in the data and identify which features influence song popularity.  
   
   > DATASET DESCRIPTION : 
       The dataset consists of 50 Spotify tracks with 16 attributes including track name, artist, 
       popularity, duration, danceability, energy, loudness, acousticness, instrumentalness, valence, and tempo. 
       These features describe both musical and emotional aspects of songs.

    > SOURCE :KAGGLE - "Spotify Songs Dataset"
    > OBJECTIVE :
           1. To analyze the popularity distribution of Spotify songs
           2. To study the relationship between popularity and audio features
           3. To identify the most popular songs
           4. To understand the mood and energy of songs
    > TOOLS USED :
           Python, Pandas, Matplotlib, Seaborn
    >
   """
import pandas as pd
import matplotlib.pyplot as plt
# Load the dataset
df = pd.read_csv('C:\\Users\\HP\\Downloads\\spotify\spotify_analysis_dataset.csv')
# Display the first few rows of the dataset
print(df.head())    
# Check dataset shape(rows, columns)
print("Dataset Shape:", df.shape)
# Check column names
print("Column Names:", df.columns)
# Check data types and missing values
print("\nDataset Info: ")
print(df.info())
# The dataset contains 50 rows and 16 columns with 
# no missing values.
# Summary statistics of numerical columns
print("\nSummary Statistics: ")
print(df.describe())
# This provides insights into the distribution of 
# numerical features and mean, minimum,maximum.


# Top 10 most popular songs
top_songs = df.sort_values(by='popularity', ascending=False).head(10)
print(top_songs[['track_name', 'artist', 'popularity']])

plt.figure()
plt.hist(df['popularity'],bins=10, color='skyblue', edgecolor='black')
plt.title('Distribution of Song Popularity')
plt.xlabel('Popularity')
plt.ylabel('Number of Songs')
plt.show()

#Popularity vs Danceability
plt.figure()
plt.scatter(df['danceability'], df['popularity'], color='orange')
plt.title('Popularity vs Danceability') 
plt.xlabel('Danceability')
plt.ylabel('Popularity')
plt.show()

#Energy vs Valence
plt.figure()
plt.scatter(df['energy'], df['valence'], color='green')
plt.title('Energy vs Valence')  
plt.xlabel('Energy')
plt.ylabel('Valence')
plt.show()

# Tempo Distribution
plt.figure()
plt.hist(df['tempo'], bins=10, edgecolor='black')
plt.title('Tempo Distribution of Songs')
plt.xlabel('Tempo (BPM)')
plt.ylabel('Number of Songs')
plt.show()
# Most songs fall under moderate tempo range, suitable for pop and dance genres.

# Correlation between features
corr = df[['popularity', 'danceability', 'energy', 'valence', 'tempo']].corr()
print(corr)
# Popularity shows positive correlation with danceability and energy.


#Key Insights:
# 1. Most songs have moderate popularity scores.
# 2. Danceability and energy have positive influence on popularity
# 3. The dataset mainly contains energetic and positive mood songs.

# Conclusion:
"""
This project analyzed Spotify songs using exploratory data analysis techniques.
The analysis revealed relationships between musical features and popularity.
Such insights can help in music recommendation and trend analysis.


PROJECT SUMMARY:
This exploratory data analysis provided insights into Spotify music features.
Danceability and energy were found to influence popularity.
The project demonstrates practical usage of Python for data analysis.
"""



