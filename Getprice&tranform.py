#!/usr/bin/env python
# coding: utf-8

# In[27]:


import math
now = time.time()
now = math.floor(now)
print(now*1000)


# In[28]:


######### ที่เลข time stampตัวเดียวกัน #######################
#########Import detetime เวลาเป็น+7ให้เอง(local)
#########Import time เวลาเป็น+0 ----->time.gmtime +0 UTC,time.localtime +7 โซนอื่นน่าจะมี
import datetime
import time
import numpy

Timea=0
Timea=math.floor(Timea/1000)
print(datetime.datetime.fromtimestamp(Timea))

timeb= 0
timeb=datetime.datetime.fromtimestamp(timeb/1000).isoformat()
print("datetime        =",timeb)

Timec=0
timec1=time.localtime(Timec/1000)
timec2=time.gmtime(Timec/1000)
print(time.strftime("time.localtime  = %Y-%m-%d %H:%M:%S", timec1))
print(time.strftime("time.gmtime     = %Y-%m-%d %H:%M:%S", timec2))


# In[29]:


### timestamp to datetime #####

starttime_stamp=1621875600000
endtime_stamp  =1621875900000

#time.gmtime +0 UTC,time.localtime +7 โซนอื่นน่าจะมี

starttime_date = time.gmtime(starttime_stamp/1000)
endtime_date = time.gmtime(endtime_stamp/1000)

#ปรับformalได้
print(time.strftime("starttime= %Y-%m-%d %H:%M:%S", starttime_date,))
print(time.strftime("endtime  = %Y-%m-%d %H:%M:%S", endtime_date,))


# In[30]:


### datetime to timestamp ####
#>>>>>>>>>>>>>>>>>>>>>>>>>>> START MAIN <<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<
startTime=datetime.datetime(2021, 5 ,25, 0, 0).timestamp()
endTime=datetime.datetime(2021, 5, 26, 0, 0).timestamp()

#ปรับ+7เป็น+0(เวลาเรานำเขาต้อง+คืน) ไม่เข้าใจว่าเวลาเรานำทำไมไม่-คืน ลองเทสกับโค้ดข้างบนได้^^^^^
#startTime+=25200
#endTime+=25200
#กรณีใช้กับBinanceไม่ต้อง+

startTime=str(round(startTime*1000))
endTime=str(round(endTime*1000))

print("startime=",startTime)
print("endtime=",endTime)


# In[238]:


#ดึงข้อมูล symble+tick+startime+endtime จาก binance
import binance
import requests 
import json
import urllib.request

market = 'BTCUSDT'
tick_interval = '1m'
#startTime = startTime 
#endTime = endTime

url = 'https://api.binance.com/api/v3/klines?symbol='+market+'&interval='+tick_interval+'&startTime='+ startTime +'&endTime=' + endTime
response = requests.get(url).json()
print(response)

#ถ้าใช้รีเควส
#response = requests.request("GET", url)
#print(response.text)
#read=pd.read_json(response.text)

#[
#  [
#    1499040000000,      // Open time
#    "0.01634790",       // Open
#    "0.80000000",       // High
#    "0.01575800",       // Low
#    "0.01577100",       // Close
#    "148976.11427815",  // Volume
#    1499644799999,      // Close time
#    "2434.19055334",    // Quote asset volume
#    308,                // Number of trades
#    "1756.87402397",    // Taker buy base asset volume
#    "28.46694368",      // Taker buy quote asset volume
#    "17928899.62484339" // Ignore.
#  ]
#]


# In[156]:


#นำpandasมาเก็บข้อมูล &save .csv file
import pandas as pd 

df=pd.DataFrame(response)

#ตัดคอลัม
df.drop(columns=6,inplace=True)
df.drop(columns=7,inplace=True)
df.drop(columns=8,inplace=True)
df.drop(columns=9,inplace=True)
df.drop(columns=10,inplace=True)
df.drop(columns=11,inplace=True)


# In[157]:


cols = ["datetime","open","high","low","close","volume"]
df.columns= cols
df


# In[158]:



for idx , row in df.iterrows():   
    
    row.datetime=math.floor((row.datetime/1000))
    row.datetime=datetime.datetime.fromtimestamp(row.datetime)
    Round=round(float(row.volume))
    df.set_value(idx,'datetime',row.datetime)
    df.set_value(idx,'volume', Round)


# In[95]:


df


# In[96]:


# &save .csv file
#df.to_csv("C:/datafeed/BTCUSDT_M1.csv")


# In[217]:


#กดได้แค่1ครั้ง ถ้ากดแล้วกดcellข้างบนใหม่
df = df.set_index("datetime")


# In[218]:


df


# In[221]:


df.groupby(pd.Grouper(freq='4min')).agg({'open': 'first', 
                                         'high': 'max',
                                         'low': 'min',
                                         'close': 'last',
                                         'volume': 'sum'})


# In[222]:


df.groupby(pd.Grouper(freq= '5min' )).agg({'open': 'first', 
                                        'high': 'max',
                                        'low': 'min',
                                        'close': 'last',
                                        'volume': 'sum'})


# In[239]:


def get_candles(symbol,tf_source,tf_dest):
        import requests 
        import json
        import urllib.request
        import pandas as pd
        
        #symbol=symbol
        #tf_source=tf_source
        
        ## url แบบคร่าวๆ
        #url = 'https://www.???????????????????.com/?symbol='+symbol+'&interval='+tf_source+'
        
        #response = requests.get(url).json()
        #data=pd.DataFrame(response)
        
#ถ้าอ่าน dataframe แล้วข้อมูลมีความผิดพลาด
#import io
#url="https://raw.githubusercontent.com/cs109/2014_data/master/countries.csv"
#s=requests.get(url).content
#data=pd.read_csv(io.StringIO(s.decode('utf-8')))

        #ดึงค่ามาจากตัวแปร df
        d0=pd.DataFrame(df)
        d0
        
        #เซ็ตอินเด็ค 
        d0 = d0.set_index("datetime")
        tf_dest=str(tf_dest)
        
        #เช็ค tf_dest
        if tf_dest=='tf_m1' :
            f='1min'
        elif tf_dest=='tf_m5' :
            f='5min'
        elif tf_dest=='tf_m15' :
            f='15min'
        elif tf_dest=='tf_m30' :
            f='30min'   
        elif tf_dest=='tf_h1' :
            f='60min'   
        elif tf_dest=='tf_h4' :
            f='4h'    
        elif tf_dest=='tf_d1' :
            f='24h'     
        elif tf_dest=='tf_M1' :
            f='1M'     
        else:
            f='1Y'
        d0=d0.groupby(pd.Grouper(freq= f )).agg({'open': 'first', 
                                         'high': 'max',
                                         'low': 'min',
                                         'close': 'last',
                                         'volume': 'sum'})
        return d0


# In[236]:


symbol    = 'BTCUSDT'
tf_source = 'tf_m1'
tf_dest   = 'tf_m15'

get_candles(symbol,tf_source,tf_dest)


# In[240]:


df


# In[ ]:




