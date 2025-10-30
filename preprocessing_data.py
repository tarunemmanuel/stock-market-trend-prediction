#import pandas module for preprocessing

import pandas as pd
import os
folder_files = []

folder_path  = "individual_stocks_recent_input_5yr"
path1 = "individual_stocks_recent_5yr"
for x,y,files in os.walk(folder_path):
    folder_files.extend(files)
    break
for x in folder_files:
    temp = folder_path +"/"+ x
    a,b = x.split(".")
    df = pd.read_csv(temp)
    df1 = pd.DataFrame({"date":df['Date']})
    df1["open"]=df["Open"]
    df1["close"]=df["Close"]
    df1["high"]=df["High"]
    df1["low"]=df["Low"]
    df1["volume"]=df["Volume"]
    df1["Name"]=a
    df1.to_csv(path1+"/"+a+"_data.csv", index=False)