
import sys, os
sys.path.append(os.path.abspath(".."))  # go one folder up (to GenAICourseApps)

from CustomModules.Package.maths import *
print(addition(90, 3))
print(subtraction(90, 3))
print(division(90, 3))
print(multiplication(90, 3))




# from  CustomModules.Package.maths import addition, subtraction, multiplication, division
# def test_operations():
#     assert addition(2, 3) == 5
#     assert subtraction(5, 3) == 2
#     assert multiplication(4, 3) == 12
#     assert division(10, 2) == 5
#     assert division(10, 0) == "Error! Division by zero."

 
