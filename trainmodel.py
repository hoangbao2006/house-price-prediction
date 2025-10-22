import pandas as pd 
import numpy as np 
from sklearn.linear_model import LinearRegression
import joblib 

np.random.seed(42)
n=300
data={
    "area":np.random.randint(40,200,n),
    "bedrooms":np.random.randint(1,5,n),
    "bathrooms":np.random.randint(1,3,n),
    "distance_to_center":np.random.randint(1,20,n)
}
data["price"]=(
    data["area"]*500+
    data["bedrooms"]*10000+
    data["bathrooms"]*8000-
    data["distance_to_center"]*2000+
    np.random.randint(-10000,10000,n)
)
df=pd.DataFrame(data)
df.to_csv("house_data.csv",index=False)

x=df[["area","bedrooms","distance_to_center"]]
y=df["price"]

model=LinearRegression()
model.fit(x,y)
joblib.dump(model,"house_model.pkl")
print ("Model trained and saved as house_model.pkl")