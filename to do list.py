



Player =  []

Total = int(input("Enter How Many player you want to add : "))

for i in range (1,Total+1):
     
     player_name = input( f"Enter palyer name{i} : ")

     Player.append(player_name)
print(f"Player names are {Player} : ")


while True :
      print("Option\n 1. ADD \n 2. updet \n 3.view \n 4. Remove\n 5. Exist  ")
      operation = int(input("Enter Your choice (1/2/3/4/5) : "))
      if operation == 1: 
          new_name = input(f"ENter the new name : ")
          Player.append(new_name)
          print (f"The name {new_name} added") 

      elif operation == 2:
           
           old_task = input("Enter the Value You want to updet : ")

           if old_task in Player:
                new= input("ENter New name : ")
                ind= Player.index(old_task)
                Player[ind] = new
                print (f" The updeted name {new} ")  

           else:
                print("The name if {old_task}not Found .") 

      elif operation ==  3:
           print (f"The list is {Player}")

      elif operation==4:
           rmv = input("Enter the value you want to remove : ")

           if rmv in Player:
                Player.remove(rmv)
                print(f"The {rmv} has removed ")

      elif operation==5:

           print("Exist .Goodbye!")
           break
      else:
           print ("Input the right option")         
                

               


       
       
               
                
                
