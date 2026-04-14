import numpy as np 

names =np.array(["Hassan ALi","Omar MOstafa","Abdelrahman Yasser","Ahmed Gamal","Youssef Ahmed"])
grades = np.array([90,40,55,70,30])
def analyze_students(names,grades):
    print ("Average:", np.mean(grades))
    print ("Max:",np.max(grades))
    print("Min:",np.min(grades))

    passed = grades>=50
    print ("Number of passed :",np.sum(passed))
    print ("Passed students",names[passed])


analyze_students(names, grades)