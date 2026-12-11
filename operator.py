print("******swimming pool entry checker*******")
age=int(input("enter your age:"))
can_swim=input("can you swim 25 meters deep? yes/no").strip().lower()
have_adult=input("do you have an adult with you? yes/no").strip().lower()

print("~~~~~~~entry decision~~~~~~~~")
if age < 4:
    print("Age group   : infant")
elif age < 12:
    print("Age group   : Child")
elif age < 18:
    print("Age group   : Teenage")
else:
    print("Age group   : Adult")

if can_swim == "yes" and have_adult == "yes":
    print("Deep pool   : Allowed - you can swim and an adult is with you.")

if age < 12 or can_swim == "no":
    print("Shallow end : Stay in the shallow end today.")

if not (have_adult == "yes"):
    print("Remind: No adult with you - tell the security .")

if can_swim != "yes" and can_swim != "no":
    print("Input error : Please answer the swimming question with yes or no.")



