# for is for loop means repeat , i is variable which can vary your value, in means it will be in range 0 to 4 , if you have 5 range so it will be one less 0 to 4
for i in range(5):
    print("Value: ", i)
    
for i in range(0,11,2):
    print("Even number :", i) 
for i in range(1,11):
    print("5 * ", i,"=",5 * i)   
    
    envs = ["dev", "test", "stage", "prod"]

for env in envs:
    print("Deploying to:", env) 
i = 1
total = 0    
for i in range(1,6):
    total = total + i
    print("Total sum :",total)  
    
 # while loop
 # while condition: code
 
i = 1

while i <= 5:
    print(i)
    i = i + 1
 
count = 5

while count > 0:
    print("Countdown:", count)
    count = count - 1

print("Blast Off")    