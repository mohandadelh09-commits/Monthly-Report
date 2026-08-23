file=[]
while True:
    print("""
    
    Monthly Expense Report Program
======================================

1. Add Expense
2. Add a Next Expense
3. View Expenses
4. Report Summary 
5. Delete All Data
6. Exit

======================================""")
    #e_c=Expense_choose
    e_c=input("Choose Number an Option:").lower()
    
    if e_c =="1" or e_c =="add expense":
        #a_d=Add Expense
        #a_c=add_category
        #a_a=add_amount
        a_d=input("Add a Date:")
        a_c=input("Add a category:")
        a_a=input("Add a Amount:")
        file= open("date.txt","w")
        file.write(f"{a_d},{a_c},{a_a}\n")
        file.close()
        print("Add a New expense with details")
        
    elif e_c =="2" or e_c == "add a next expense":
        #a_d=Add Expense
        #a_c=add_category
        #a_a=add_amount
        a_d=input("Add a next Date:")
        a_c=input("Add a next category:")
        a_a=input("Add a Amount:")
        file= open("date.txt","a")
        file.write(f"{a_d},{a_c},{a_a}\n")
        file.close()
        print("Add a Next expense with details")
        
    elif e_c =="3" or e_c =="view expenses":
        file=open("date.txt","r")
        
        print("\n--- All Expenses ---")
        print(f"{'No.':<5}{'DATA':<20}{'CATEGORY':<15}{'AMOUNT':<25}")
        print("-" * 65)
        for i, line in enumerate (file, start=1):
            data=line.strip().split(",")
            print(f"{i:<5}{data[0]:<15}{data[1]:<20}{data[2]:<25}")
        file.close()
    
    elif e_c =="4" or e_c =="report summary":
        file=open("date.txt","r")
        s={}
        g_t=0
        
        for line in file:
            data = line.strip().split(",")
            d=data[0]
            c=data[1]
            a=float(data[2])
            
            g_t +=a
            if c in s:
                s[c] += a
            else:
                s[c] = a
        
        file.close()
        print("----- SUMMARY REPORT -----")
        print(f"{'CATEGORY':<15}{'Total':<10}{'Percentage':<10}")
        
        for c, t in s.items():
            p=(t / g_t) *100
            print(f"{c:<15}{t:<10.2f}{p:<8.2f}%")
        
        print("-"*40)
        print(f"\nGRAND TOTAL:{g_t:.2f}")
    
    elif e_c=="5" or e_c=="delete all data":
                de=input(" enter to delete all data (y/n):")
                if de =="yes" or de =="y":
                    file=open("date.txt","w")
                    file.close()
                    print("✅ Delete  all data added successfully!")
                else:
                    print("don't Delete all data added successfully!")
            
                
    elif e_c=="6" or e_c=="exit":
        print("Thank you, and we wish you a nice day.")
        break
    else:
        print("not faound in data, please Try again")