import numpy as np
import pickle
from warnings import filterwarnings
filterwarnings("ignore")


RF=pickle.load(open("RandomForest.pkl","rb"))


data = np.array([[4,3,6,2,0,3,3,3,2,2,9,1,11,1,5,160,1]])
prediction = RF.predict(data)[0]
print(prediction)
if prediction ==1:
    print("Churn")
else:
    print("No Churn")



data = np.array([[13,3,10,3,1,3,4,0,2,0,8,0,11,2,11,209,1]])
prediction = RF.predict(data)[0]
print(prediction)
if prediction ==1:
    print("Churn")
else:
    print("No Churn")
