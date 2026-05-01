import pandas as pd 

try:
   s = int(input("Enter total students  : "))
   student_details ={}
   n = int(input(f"Enter Total Subjects : "))
   for stu in range(s):
     x = str(input("\n\nEnter Full Name of student : ")).upper()
     sub_ = []
     marks_ = []
     grade_ = []
     for i in range(n):
       sub = str(input(f" Enter subject   : ")).upper()
       sub_.append(sub)
       
       while True:
         marks = float(input(f"Enter marks obtained in {sub}  : "))
         if marks >= 0 and marks <= 100:
           marks_.append(marks)
           if marks >= 90:
             grade_.append('A+')
           elif marks >= 85:
             grade_.append('A')
           elif marks >= 80:
             grade_.append('B+')
           elif marks >= 70:
             grade_.append('B')
           elif marks >= 55:
             grade_.append('C')
           elif marks >= 33:
             grade_.append('D')
           else :
             grade_.append('F')
           break
         else:
           print("Invalid number ! please enter marks obtained in between 1-100")
     total_marks = sum(marks_)
     result = grade_.count('F')/n 
     dum ={}
     dum['Subjects'] = sub_
     dum['Marks'] = marks_
     dum['Grade'] = grade_
     student_details[x] = dum
     df = pd.DataFrame(student_details[x])
     print('\n'*3,' Student Name  : ',x)
     print('Total Subjects  : ',n)
     print('\n','='*35)
     print('         Marksheet ')
     print('='*35)
     print("\n"*3,df)
     if result == 0 :
       print('\nOVERALL RESULT  : PPROM')
     elif result < 0.5 :
       print('\nOVERALL RESULT  : BPROM')
     else :
       print('\nOVERALL RESULT  : FAIL')
     
     print('\nPERCENTAGE  : ',total_marks/(n*100)*100,'%')
     print('\n'*4,'PPROM  :  PASS PROMOTED')
     print('BPROM  :  BACK PROMOTED')

except Exception as err:
   print(f"An error occurred due to {err}")
