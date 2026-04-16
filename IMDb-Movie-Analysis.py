#!/usr/bin/env python
# coding: utf-8

# In[2]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load the dataset
data = pd.read_csv("IMDB-Movie-Data.csv")


# In[4]:


# Display the first five rows of the dataframe
data.head(5)


# In[6]:


# Display the last five rows of the dataframe
data.tail(5)


# In[8]:


#Find Number of Rows And Number of Columns of dataframe
print('Number of Rows: ', data.shape[0])
print('Number of Columns', data.shape[1])


# In[10]:


# Get basic information about the dataset
data.info()


# In[12]:


# Get summary statistic
data.describe()


# In[14]:


# Check for missing values
data.isnull().sum()


# In[16]:


# Drop rows with missing values
data_cleaned = data.dropna()


# In[18]:


# Check again for missing values
print(data_cleaned.isnull().sum())


# In[20]:


# Remove duplicate rows
data_cleaned = data_cleaned.drop_duplicates()


# In[22]:


# Check that if all duplicates are removed
print(data_cleaned.duplicated().sum())


# In[24]:


# Save cleaned dataset
data.to_csv("cleaned_imdb.csv", index=False)


# In[26]:


# Distribution of Movies by Year
plt.figure(figsize=(10, 6))
sns.histplot(data=data, x='Year', binwidth=1, kde=False, color='skyblue')
plt.title('Distribution of Movies by Year')
plt.xlabel('Year')
plt.ylabel('Number of Movies')
plt.xticks(rotation=45)
plt.show()


# In[28]:


# Distribution of Movies by IMDB Rating
plt.figure(figsize=(10, 6))
sns.histplot(data=data, x='Rating', binwidth=0.5, kde=True, color='salmon')
plt.title('Distribution of Movies by IMDB Rating')
plt.xlabel('Rating')
plt.ylabel('Number of Movies')
plt.show()


# In[32]:


# Revenue vs IMDB Rating
plt.figure(figsize=(10, 6))
sns.scatterplot(data=data, x='Rating', y='Revenue (Millions)', alpha=0.6, color='green')
plt.title('Revenue vs IMDB Rating')
plt.xlabel('IMDB Rating')
plt.ylabel('Revenue (Millions)')
plt.show()


# In[34]:


# Metascore vs IMDB Rating
plt.figure(figsize=(10, 6))
sns.scatterplot(data=data, x='Rating', y='Metascore', alpha=0.6, color='blue')
plt.title('Metascore vs IMDB Rating')
plt.xlabel('IMDB Rating')
plt.ylabel('Metascore')
plt.show()


# In[38]:


# Movies by Genre
data['Genre'] = data['Genre'].astype(str)
genre_data = data.assign(Genre=data['Genre'].str.split(',')).explode('Genre')
genre_data = genre_data.groupby('Genre').size().reset_index(name='Number_of_Movies')
plt.figure(figsize=(12, 8))
sns.barplot(data=genre_data, y='Genre', x='Number_of_Movies',hue='Genre', palette='viridis')
plt.title('Number of Movies by Genre')
plt.xlabel('Number of Movies')
plt.ylabel('Genre')
plt.show()


# In[60]:


# Correlation Heatmap
plt.figure(figsize=(10, 8))
sns.heatmap(data.corr(numeric_only=True), annot=True, cmap='coolwarm', fmt='.2f')
plt.title('Correlation Heatmap of Movie Metrics')
plt.show()


# In[52]:


# Top 10 Directors by Rating (Filter for directors with at least 2 movies)
top_directors = data.groupby('Director')['Rating'].mean().sort_values(ascending=False).head(10)
plt.figure(figsize=(10, 6))
top_directors.plot(kind='barh', color='thistle')
plt.title('Top 10 Directors by Average IMDB Rating')
plt.gca().invert_yaxis()
plt.show()


# In[46]:


# Updated Box Plot to remove FutureWarning
plt.figure(figsize=(12, 6))
sns.boxplot(x='Year', y='Rating', data=data, hue='Year', palette='Set3', legend=False)
plt.title('IMDB Rating Distribution by Year')
plt.xticks(rotation=45)
plt.show()


# In[62]:


# Runtime vs Rating with Revenue as Bubble Size
plt.figure(figsize=(12, 8))
scatter = sns.scatterplot(
    data=data, 
    x='Runtime (Minutes)', 
    y='Rating', 
    size='Revenue (Millions)', 
    hue='Rating', 
    palette='viridis', 
    sizes=(20, 500), 
    alpha=0.6
)
plt.title('Movie Impact: Runtime vs. Rating (Size = Revenue)')
plt.legend(bbox_to_anchor=(1.05, 1), loc=2, borderaxespad=0.)
plt.show()


# In[ ]:




