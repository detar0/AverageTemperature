# -*- coding: utf-8 -*-
"""Untitled15.ipynb

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import zipfile

with zipfile.ZipFile("/content/GlobalLandTemperatures_GlobalLandTemperaturesByMajorCity.csv.zip") as zip_ref:
  zip_ref.extractall("/content")

df=pd.read_csv("/content/GlobalLandTemperatures_GlobalLandTemperaturesByMajorCity.csv")
print(df.head())
print(df.tail())
# Checking for Nan values
print(df.isnull().sum())
# Got some in AverageTemperature, dropping them
df=df.dropna()
print(df.isnull().sum())

# Converting to numeric
df["dt"]=pd.to_datetime(df["dt"])
# Converting years
df["dt"]=df["dt"].dt.year
print(df["dt"].head())
# Filtering data for the period between 1994 and 2010
yre=df[(df["dt"] >=1994) & (df["dt"] <=2010)]
print(yre.head())

# Choosing the top 15 warmest countries
data_df=yre.groupby("Country")["AverageTemperature"].mean().nlargest(15).index
df_top = yre[yre["Country"].isin(data_df)]
# Choosing the top 15 warmest cities
data_df_c=yre.groupby("City")["AverageTemperature"].mean().nlargest(15).index
df_top_c = yre[yre["City"].isin(data_df_c)]
print(df_top)
# Creating the pivot for countries
pivot_df=df_top.pivot_table(
    index="dt",
    columns="Country",
    values="AverageTemperature",
    aggfunc="mean"
)
# Creating the pivot for cities
pivot_df_c=df_top_c.pivot_table(
    index="dt",
    columns="City",
    values="AverageTemperature",
    aggfunc="mean"
)
# Setting up themes
sns.set_theme(style="whitegrid")
sns.set_palette("deep")


# Creating the chart for countries
plt.figure(figsize=(14,8))
sns.heatmap(
    pivot_df,
    annot=True,
    fmt=".1f",
    cmap="coolwarm",
    cbar=True,
    square=False,
    linewidths=0.5,
    cbar_kws={"label":"Average Temperature"}
)
plt.title("Heatmap: 15 Warmest Countries Average Temperature")
plt.ylabel("Years")
plt.xlabel("Countries")
plt.tight_layout()
plt.show()


# Creating the chart for cities
plt.figure(figsize=(14,8))
sns.heatmap(
    pivot_df_c,
    annot=True,
    fmt=".1f",
    cmap="coolwarm",
    cbar=True,
    square=False,
    linewidths=0.5,
    cbar_kws={"label":"Average Temperature"}
)
plt.title("Heatmap: 15 Warmest Cities Average Temperature")
plt.ylabel("Years")
plt.xlabel("Cities")
plt.tight_layout()
plt.show()
