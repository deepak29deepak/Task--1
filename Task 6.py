#PROJECT
# #smart assistant
# import os
# import pywhatkit as pk
# import datetime as dt
# import calendar as c
# import pyttsx3
# import time as t
# import webbrowser as wb
# import winsound
# import qrcode


# # print("=========================")
# # print(" SMART STUDENT ASSISTANT")
# # print("=========================")
# print("1. Add Study Task",)
# print("2. View All Task",)
# print("3. Search Task")
# print("4. Update Task")
# print("5. Delete Task")
# print("6. Display current date and time")
# print("7. Display Monthly Calendar")
# print("8. Check Pending and Overdue Tasks")
# print("9. Voice Assistant")
# print("10. Desktop Notification")
# print("11. Play Alert Sound")
# print("12. Open Educational Websites")
# print("13. Generate QR Code")
# print("14. File Handling Operations")
# print("15. Exit")
# print("=========================")
# while True:
#      x=int(input("Enter Your choice:"))
# a={1:"Add Task:"}
# tasks = []
# def add_task():
#   name = input("Enter Task name: ")
#   due_date = input("Enter Due Date (DD-MM-YYYY): ")
#   tasks.append({"name": name, "due_date": due_date})
#   print("Task Added Successfully!!")
# if x == 1:
#   print("1. Add Study Task")
#   add_task()
# elif x == 2:
#   print("2. view all task")
#   def view_task():
#     if len(tasks) == 0:
#       print("No task available")
#     else:
#       for task in tasks:
#         print("Tasks:", task["Name"])
#         print("Date:", task["date"])
#   view_task()
# elif x == 3:
#   s = input("Search name: ")
#   for t in tasks:
#     if s in t["Name"]:
#       print(t["Name"], t["date"])

# elif x == 4:
#      print("4. update task")
#      tasks = []
#      def update_task():
#           print(tasks)
#           n = int(input("Enter task number: "))
#           new_task = input("Enter new task: ")
#           tasks[n - 1]["name"] = new_task
#           print("Task updated successfully!")

# elif x == 5:
#      print("5. delete task")
#      def delete_task():
#           print(tasks)
#           n = int(input("Enter task number to delete: "))
#           tasks.pop(n - 1)
#           print("Task deleted successfully!")
#      delete_task()
# elif x==6:
#      print("6. Display current date and time")
# print(t.strftime("Current Date: ""%d-%m-%y"))
# print(t.strftime("Current Time: ""%H:%M AM"))
# elif x==7:
#       print("7. Display Monthly Calendar")
#       y=int(input("Enter month:"))
#       z=int(input("Enter year:"))
#       print(c.month(z,y))
# elif x==8:
#      print("8. Check Pending and Overdue Tasks")

# elif x==9:
#      print("9. Voice Assistant")
#      engine=pyttsx3.init()
#      engine.setProperty('rate',120)
#      engine.say("Tasks are pending")
#      engine.runAndWait()


# elif x==10:
#       print("10. Desktop Notification")
#       winsound.MessageBeep(winsound.MB_OK)
# elif x==11:
#      print("Tasks are pending")
#      winsound.MessageBeep(winsound.MB_ICONEXCLAMATION)

# elif x==12:
#       print("12. Open Educational Websites")
#       wb.open_new_tab("https://www.magnetbrains.com")

# elif x==13:
#     print("13. Generate QR Code")
# import qrcode
# website = "https://www.magnetbrains.com"
# img = qrcode.make(website)
# img.save("qrcode.png")
# print("QR Code Generated!!")

# elif x==14:
#      print("14. File Handling Operations")
# elif x==15:
#      print("15. EXIT")
#      print("Thank you for using")
#      print("SMART STUDENT ASSISTANT")

# else:
#      print("Choice not found")





