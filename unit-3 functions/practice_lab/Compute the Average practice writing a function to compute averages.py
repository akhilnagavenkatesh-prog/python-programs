"""Compute the Average”: practice writing a function to compute averages"""
t=int(input())
for _ in range(t):
    a,b= map(int,input().split())
    print(a%b)
