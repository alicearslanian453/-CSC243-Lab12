# -*- coding: utf-8 -*-
"""
Created on Fri Nov 27 19:37:37 2026

@author: lenovo
"""

records = {}

try:
    with open("scores.txt") as file:         
        content = file.read()                
        lines = content.split("\n")          
        for line in lines:
            if line != "":                   
                parts = line.split(",")      
                if parts[1].isdigit():       
                    records[parts[0]] = int(parts[1])   
                

    if "Karim" in records:                   
        print(records["Karim"])              
    print(len(records))                      

    if "Maya" in records:
        records["Maya"] = 88                 
    if "Nour" in records:
        del records["Nour"]                  

    with open("scores.txt", "w") as file:    
        for name in records:                 
            file.write(name + "," + str(records[name]) + "\n")   

    with open("pass.txt", "w") as file:      
        for name in records:
            if records[name] >= 60:          
                file.write(name + "\n")      
except FileNotFoundError:
    print("File not found.")                 