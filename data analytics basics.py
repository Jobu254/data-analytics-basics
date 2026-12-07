#COMMENTS
NUMBER=1+1
print(NUMBER+3)
type(NUMBER)
sector = "manufacturing"
year=2026
label=f"{sector.title()} sector, {year} report"
print(label)
ans=7.4<8.0
print(ans)

#for loop
countries = ["Italy", "Germany", "France"]
for country in countries:
    print(f"\n{country}")
#for i in range(1, 6):
    #print(i)

#while loop
count = 0
while count <= 20:
    print(count)
    count += 1

#lists
gdp_growth = [1.2, 0.8, -0.3]
gdp_growth.append(2.1)
print(gdp_growth[0:3])

#function with default argument
def add_one(value):
    return value + 1

result = add_one(4)
print(result)
#function with string formatting
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}"

print(greet("Mia")  )                # "Hello, Mia"
print(greet("Mia", greeting="Hi"))   # "Hi, Mia"

#enumerate function
countries = ["Italy", "Germany", "France"]

for index, country in enumerate(countries):
    print(index, country)

#zip function
countries = ["Italy", "Germany"]
gdp = [2.1, 4.1]

for country, value in zip(countries, gdp):
    print(country, value)


    #dictionary
    country = {
    "name": "Italy",
    "gdp": 2114700,
    "population": 59000000
}
    print(country["gdp"])

    #sets - unordered collection of unique elements
    values = {1, 1, 2, 3}
print(values)

# error handling
for value in ["n/a", "3.5", "4.2", "invalid", "5.1"]:
    try:
        print(float(value))
    except ValueError:
        print(f"Skipping invalid value: {value}")

#numpy
import numpy as np
growth = np.array([1.5, 2.6, 3.1, 4.2, 5.0])
growth_pct = growth * 100
print(growth_pct)

growth = np.array([1.2, 0.8, -0.3, 2.1, 1.5])
risk_flag = np.where(growth < 0, "RISK", "OK")
print(risk_flag)

average = growth.mean()
rounded_average = np.round(average, 2)
print(rounded_average)

#pandas
import pandas as pd

data = {
    "country": ["Italy", "Germany"],
    "gdp": [2114700, 4121000],
}

df = pd.DataFrame(data)
print(df)
#loading data from a CSV file
    #df = pd.read_csv("countries.csv")
    #print(df.head())

#print(df.describe())
#print(df["gdp"].describe())

#checking for missing values
#df.isna()
#print(df.isnull().sum())
#missing = df.isna().sum()
#print(missing)

#selecting columns
    #print(df[["country", "gdp"]]) #two columns(dataframe)
    #print(df["country"])     #one column(series)

#selecting rows
#df.loc[0]       # row with index label 0
#df.iloc[0]      # first row by position
#df.iloc[0:2]    # first two rows by position

#filtering
#df[df["gdp"] > 3_000_000]

#filtered = df[
    #(df["gdp"] > 2_500_000) &
    #(df["gdp"] < 4_000_000)
#]
# & - logical AND
# | - logical OR

#df["region"].value_counts() - counts how often each category appears in that column.
#df.sort_values("gdp", ascending=False) - sorts the dataframe by the "gdp" column in descending order.

#dealing with missing values
#df_without_missing = df.dropna() - removes rows with missing values.
#df_filled = df.fillna(value) - replaces missing values with the value you choose

#duplicates
#df.duplicated().sum() - counts the number of duplicate rows in the dataframe.
#df=df.drop_duplicates() - removes duplicate rows from the dataframe.

#type conversion
#df["gdp"] = df["gdp"].astype(float) - converts the "gdp" column to float type.
#df["year"] = pd.to_datetime(df["year"]) - converts the "year" column to datetime type.

#renaming columns
#df.rename(columns={"old_name": "new_name"}, inplace=True) - renames a column in the dataframe.
#df.rename(columns={"country": "Country", "gdp": "GDP"}, inplace=True) - renames the "country" column to "Country" and the "gdp" column to "GDP".
#df=df.rename(columns={"country": "Country", "gdp": "GDP"}) - renames the "country" column to "Country" and the "gdp" column to "GDP".

#structural cleaning
#df["country"] = df["country"].str.strip().str.title() - removes leading/trailing whitespace and capitalizes the first letter of each word in the "country" column.
 
 #replacing
 #df["country"] = df["country"].str.replace(
   # "U.S.", "United States", regex=False
#) - replaces "U.S." with "United States" in the "country" column.

#replacing values
#df["gdp"] = df["gdp"].replace({0: np.nan}) - replaces 0 values with NaN in the "gdp" column.

#df["country"].unique() - returns an array of unique values in the "country" column.

#combining numpy and pandas
#df["gdp_category"] = np.where(df["gdp"] > 3_000_000, "High", "Low") - creates a new column "gdp_category" based on the values in the "gdp" column.

#def classify(rate):
    #if rate < 2:
        #return "low"
    #elif rate <= 4:
        #return "target"
    #return "high"

#df["inflation_level"] = df["inflation"].apply(classify) - applies the classify function to the "inflation" column and creates a new column "inflation_level".

#changing values in a column
#df["country"] = df["code"].map({
    #"IT": "Italy",
    #"DE": "Germany",
    #"US": "United States"
#}) - maps the values in the "code" column to new values in the "country" column.

#bins
#bins = [-float("inf"), 2,3,4, float("inf")]
#labels = ["low", "target", "high"]

#df["inflation_level"] = pd.cut(
    #df["inflation"],
    #bins=bins,
    #labels=labels
#) - creates a new column "inflation_level" by binning the values in the "inflation" column into categories based on the specified bins and labels.


#grouping and aggregating
#grouped = df.groupby("country") - groups the dataframe by the "country" column     

#aggregated = grouped["gdp"].mean() - calculates the mean of the "gdp" column for each group.

import matplotlib.pyplot as plt

#line chart
years = [2019, 2020, 2021]
growth = [0.3, -8.9, 8.3]

plt.plot(years, growth, marker="o")
plt.title("GDP growth")
plt.xlabel("Year")
plt.ylabel("% growth")
plt.show()

#bar chart
categories = ["A", "B", "C"]
values = [5, 3, 7]

plt.bar(categories, values)
plt.title("Values by category")
plt.show()

#histogram
returns = [-2.0, -0.5, 0.2, 0.4, 1.3, 1.7]

plt.hist(returns, bins=5, edgecolor="black")
plt.xlabel("Return")
plt.ylabel("Number of observations")
plt.show()

#scatter plot
inflation = [1.2, 0.8, -0.3, 2.1, 1.5]
gdp=[2.1, 4.1, 3.5, 5.0, 6.2]
plt.scatter(gdp, inflation)
plt.xlabel("GDP")
plt.ylabel("Inflation")
plt.show()

#customizing plots
plt.figure(figsize=(8, 5))
plt.plot(years, growth, label="GDP growth")
plt.title("GDP growth over time")
plt.xlabel("Year")
plt.ylabel("% growth")
plt.legend()
plt.savefig("chart.png")
plt.show()

#subplots
countries=["Kenya","uganda","italy","Greece","malta"]
fig, axes = plt.subplots(1, 2, figsize=(10, 4))

axes[0].plot(years, growth)
axes[1].bar(countries, gdp)

plt.tight_layout()
plt.show()

#seaborn
import seaborn as sns
import matplotlib.pyplot as plt

unemployment = [5.0, 4.5, 6.2, 3.8, 7.1]
inflation = [1.2, 0.8, -0.3, 2.1, 1.5]
data = pd.DataFrame({
    "country": ["Italy", "Germany", "France", "Spain", "Greece"],
    "unemployment": unemployment,
    "inflation": inflation
})

sns.scatterplot(
    data=data,
    x="unemployment",
    y="inflation",
    hue="country"
)
plt.title("Unemployment vs Inflation")
plt.xlabel("Unemployment Rate (%)")
plt.ylabel("Inflation Rate (%)")
plt.show()
#boxplot
sns.boxplot(
    data=data,
    x="country",
    y="unemployment"
)
plt.title("Unemployment by Country")
plt.xlabel("Country")
plt.ylabel("Unemployment Rate (%)")
plt.show()

#pairplot
sns.pairplot(data=data, vars=["unemployment", "inflation"], hue="country") 
plt.show()

#correlation heatmap
correlation_matrix = data[["unemployment", "inflation"]].corr()
sns.heatmap(correlation_matrix, annot=True, cmap="coolwarm", center=0)
plt.title("Correlation Matrix")
plt.show()