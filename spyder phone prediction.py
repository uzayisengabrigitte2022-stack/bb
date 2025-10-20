# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

import pickle
import pandas as pd
import numpy as np
loaded_model =pickle.load(open ('C:/Users/user/Desktop/prediction on pc/phone_sales_data.sav','rb'))
new_phone= pd.DataFrame([{
    'Screen Size (inches)':6.2,
    'RAM (GB)':4,
    'Storage (GB)':64,
    'Battery Capacity (mAh)':4000,
    'Camera Quality (MP)':48, 
}])

new_phone


new_predicted_price = loaded_model.predict(new_phone)

print('predicted price for new phone:', new_predicted_price[0])