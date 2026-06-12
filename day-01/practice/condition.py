
env = input("Enter your env")




if env == "prod":
    print("Don't deploy on friday")

elif env =="dev":
   print("Safe to deploy anydays")

elif env =="stage":
     print("good to go")    
else:
        print("unkonow env")