import pandas as pd
df1=pd.read_csv("titles.csv",delimiter=",")
df2=pd.read_csv("credits.csv",delimiter=",")
df=pd.merge(df1,df2,on="id")
print(df.columns)
print(df.shape)
df.info()
print(df.describe())
print(df.isna().sum())
pd.set_option("display.max_columns",None)
#i made a mistake when i merge both data and when i count such as average imdb score i used df without removing duplicates
#then i realise that it gives wrong answer because instead of 
#1 movie - 1 imdb score 
#it becomes
# many row of same movies with equal to number of person in movie resulting in giving wrong averages
#thats biggest lesson i had learn from by big mistake
print("="*60)
print("more recommend type")
print(df1.groupby("type")["imdb_score"].mean())#which is more recommend in terms of imdb score
print("="*60)
# #more popular type
print("="*60)
print("more popular type")
print(df1.groupby("type")["tmdb_popularity"].mean())
print("="*60)

df2010g=df1[df1["release_year"]>2010].groupby("type")[["imdb_score","tmdb_popularity"]].mean()
df2010g["time line"]=["after 2010","after 2010"]
df2010l=df1[df1["release_year"]<=2010].groupby("type")[["imdb_score","tmdb_popularity"]].mean()
df2010l["time line"]=["before 2010","before 2010"]
df2020=df1[df1["release_year"]>=2020].groupby("type")[["imdb_score","tmdb_popularity"]].mean()
df2020["time line"]=["after 2019","after 2019"]
df_time_line=pd.concat([df2010l,df2010g,df2020])
print("="*60)
print("movie types score and popularity before 2010, between 2010 and 2020, and after 2020")
print(df_time_line)
print("="*60)
table_year=df1.pivot_table(index="release_year",columns="type",values="id",aggfunc="count")
pd.set_option("display.max_rows",None)

certificate_Df=df1[df1["age_certification"].isin(["R","PG-13","TV-MA"])]
no_of_movies=certificate_Df.pivot_table(index="release_year",columns="age_certification",values="id",aggfunc="count")
popularity_movies=certificate_Df.pivot_table(index="release_year",columns="age_certification",values="tmdb_popularity",aggfunc="mean")
certification_analysis=pd.merge(no_of_movies,popularity_movies,on="release_year")
overall=pd.merge(table_year,certification_analysis,on="release_year")
print("="*60)
print("certification wise comparison")
print(overall)#there is lot more popularity in pg-13 despite of making less movies
print("="*60)
print("="*60)
print("top genres")
print(df1.groupby("genres")[["tmdb_popularity","imdb_score"]].mean().head(3))#top 3 genres
print("="*60)
print("="*60)
print("persons to appeat most times year wise")
print(df.groupby("release_year")[["name","role"]].agg({"name":"value_counts"}).groupby(level=0).head(3))#person to appear most times by year
print("="*60)

directors_df=df[df["role"]=="DIRECTOR"]
print("="*60)
print("directors to give best movies according to imdb score")
print("it will also depend on other thing such as number of movies")
print(directors_df.groupby(["role","name"])[["imdb_score"]].mean().sort_values("imdb_score",ascending=False).head())
print("="*60)

print("="*60)
print("most popular movies")
print(df1.groupby("title")[["tmdb_popularity"]].mean().sort_values("tmdb_popularity",ascending=False).head())
print("="*60)
print("="*60)
print("shows with most seasons")
print(df1.groupby("title")[["seasons"]].mean().sort_values("seasons",ascending=False).head())
print("="*60)
movie_=df1[(df1["type"]=="MOVIE") & (df1["tmdb_popularity"].notna())]
movie_runtime= (movie_.groupby("title")[["runtime","tmdb_popularity"]].agg({"tmdb_popularity":"mean","runtime":"mean"}).sort_values("tmdb_popularity",ascending=False))
# Analyze the relationship between runtime and popularity.
print("="*60)
print("movie runtime with popularity")
print(movie_runtime.head(25))
print(movie_runtime.sample(5))
print(movie_runtime.tail())
print("="*60)
# Among the top 25 most popular movies,
# most runtimes fall between 90 and 120 minutes.
# This is an observation rather than proof that runtime
# causes higher popularity.
print("="*60)
print("country wise total number of movies / shows")
print(df1.groupby("production_countries")["production_countries"].value_counts().sort_values(ascending=False).head(3))
print("="*60)
print("="*60)
print("directors to give popular movies")
print("it is not exact it depends on several other things such as no of movies")
print(directors_df.groupby(["role","name"])[["tmdb_popularity"]].mean().sort_values("tmdb_popularity",ascending=False).head())
print("="*60)
