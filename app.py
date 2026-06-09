from flask import Flask,request,render_template
import numpy as np
import re
import pickle
with open("laptop_price_predictor.pkl","rb") as file:
    lr=pickle.load(file)
app=Flask(__name__)
@app.route("/",methods=["GET","POST"])
def func():
    if(request.method=="POST"):
        ls=["inches","ram","weight","ppi","touchscreen","ips panel","amd","intel core i3","intel core i5","intel core i7","others","amd gpu","arm gpu","intel gpu","nvidia gpu","other os","mac","windows","acer","apple","asus","dell","hp","lenovo","msi","other brand","razer","toshiba","2in1","gaming","netbook","notebook","ultrabook","workstation","ssd","hdd","hybrid","flash"]
        arr=np.zeros(len(ls))
        
                
        #inches
        inches=request.form.get("inch_get")
        inch_ls=re.findall(r"\d+",inches)
        inches=((int(inch_ls[0])+int(inch_ls[1]))/2)
        arr[0]=inches
        #ram
        ram=request.form.get("ram_get") 
        arr[1]=int(ram)
        #weight
        weight=request.form.get("weight_get")
        pattern=re.findall(r"\d+",weight)
        weight=((int(pattern[0])+int(pattern[1]))/2)
        arr[2]=weight
        #ppi
        scr=request.form.get("screenreso_get")
        temp_ls=re.findall("\d+",scr)
        width=int(temp_ls[0])
        height=int(temp_ls[1])
        ppi=(((width*width)+(height*height))**0.5)/inches
        arr[3]=ppi
        
        #touchscreen
        touchscr=request.form.get("touchscreen_get")
        arr[4]=int(touchscr)

        #ips_panel
        ips=request.form.get("ips_get")
        arr[5]=int(ips)
        #processor
        proc=request.form.get("proc_get")
        ind=ls.index(proc)
        arr[ind]=1
        #gpu
        gpu=request.form.get("gpu_get")
        index=ls.index(gpu)
        arr[index]=1
        #os
        os=request.form.get("os_get")
        index_os=ls.index(os)
        arr[index_os]=1
        #brand
        brand=request.form.get("brand_get")
        index_brand=ls.index(brand)
        arr[index_brand]=1
        #type
        type=request.form.get("type_get")
        index_type=ls.index(type)
        arr[index_type]=1
        
        #memory get
        memory=request.form.get("memory_get")
        m_size=request.form.get("m_size")

       
        index_size=ls.index(memory)
        arr[index_size]=int(m_size)
         
        #Providing arr to model
        arr=arr.reshape(1,38)
        prediction=np.exp(lr.predict(arr))
        prediction=round(prediction[0],3)#to show only last 3 digits after decimal
        
        
        return render_template("htmlfile.html",word=prediction)

    else:
        return render_template("htmlfile.html",word="")
if(__name__=="__main__"):

    app.run(debug=True)