#generate 20 random numbers; print min,max,avg,even of count
import random
list=[random.randint(1,100) for i in range(20)]
min=min(list)
max=max(list)
avg=sum(list)/len(list)
even_c=sum(1 for i in list if i%2==0)
print("20 random numbers from 1 to 100\n",list)
print("minimum value: ",min)
print("maximum value: ",max)
print("average value: ",avg)
print("even numbers count: ",even_c)
