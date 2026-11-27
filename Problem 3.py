# -*- coding: utf-8 -*-
"""
Created on Fri Nov 27 19:40:13 2026

@author: lenovo
"""

def points_by_team(scores, teams):           
    result = {}                              
    for team in teams:                       
        total = 0                            
        for player in teams[team]:           
            total = total + scores[player]   
        result[team] = total
    return result                            


scores = {}                                  
teams = {}                                   

with open("players.txt") as file:            
    content = file.read()                    
    lines = content.split("\n")              
    for line in lines:
        if line != "":                       
            name, points, team = line.split()    
            scores[name] = int(points)       
            if team in teams:                
                teams[team].append(name)     
            else:
                teams[team] = [name]         

print("Scores:", scores)
print("Teams:", teams)
print("Points by team:", points_by_team(scores, teams))