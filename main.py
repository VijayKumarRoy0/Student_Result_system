
from student import *
from login import login
from analysis import (
    result_analysis,
    class_topper,
    top_3_students,
    grade_report,
    export_report,
    dashboard

)
# ==========================
# LOGIN
# ==========================

if not login():
    exit()
while True:
    print("\n" + "=" * 45)
    print("      STUDENT RESULT ANALYSIS SYSTEM")
    print("=" * 45)

    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Result Analysis")
    print("7. Class Topper")
    print("8. Add Subject")
    print("9. Remove Subject")
    print("10. Top 3 Students")
    print("11. Grade Report")
    print("12. Export Report")
    print("13. Sort Students")
    print("14. Dashboard")
    print("15. Exit")

    choice = input("\nEnter your choice : ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        result_analysis()

    elif choice == "7":
       class_topper()
    elif choice == "8":
      add_new_subject()

    elif choice == "9":
        remove_subject_menu()

    elif choice == "10":
        top_3_students()

    elif choice == "11":
        grade_report() 

    elif choice == "12":
        export_report()

    elif choice == "13":
        sort_students()

    elif choice == "14":
        dashboard()

    elif choice == "15":
        print("\nThank You 😊")
        break

    else:
        print("\nInvalid Choice")