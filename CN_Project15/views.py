from django.shortcuts import render
from django.http import JsonResponse
import sqlite3
import string
import random

def Login(request, inuser, inpass):
    con = sqlite3.connect("E:\کارشناسی ارشد\شبکه های کامپیوتری\پروژه ها\Project13\Project13.db")
    cur = con.cursor()
    res = cur.execute("SELECT * FROM UserInfo WHERE Username = ? AND Password = ?", (inuser, inpass))
    row = res.fetchone()
    
    if row is not None:
        token = Token(inuser, inpass)
        O = f'Authentication was successful, Your personal Token is {token}'
    else:
        O = 'Either the password is wrong or the username is invalid, relogin by reloading the API'
    
    con.close()
    return JsonResponse({"Output": O})


def Token(inuser, inpass):
    init = string.ascii_letters + string.digits
    Hash = random.choices(init, k=16)
    token = ''.join(Hash)
    con = sqlite3.connect("E:\کارشناسی ارشد\شبکه های کامپیوتری\پروژه ها\Project13\Project13.db")
    cur = con.cursor()
    cur.execute("UPDATE UserInfo SET Token = ? WHERE Username = ? AND Password = ?", (token, inuser, inpass))
    con.commit()
    con.close()
    
    return token 


def Addition(request, num1, num2):
    add = num1 + num2
    header_token = request.headers.get("Authorization", "") # Using Postman
    con = sqlite3.connect("E:\کارشناسی ارشد\شبکه های کامپیوتری\پروژه ها\Project13\Project13.db")
    cur = con.cursor()
    res = cur.execute("SELECT * FROM UserInfo WHERE Token = ?", (header_token,))
    row = res.fetchone()
    
    if row is not None:
        return JsonResponse({"Output": f'Result = {add}'}, status=200)
    else:
        return JsonResponse({"Output": 'Authorization failed, the provided token is not valid'}, status=401)




















   
    
