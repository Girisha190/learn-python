class_a={"Asha","Ravi","Priya","Dev","Ravi","Meera"}
class_b={"Ravi","Dev","Kiran","Nisha","Asha","kiran"}
# All unique students across both classes (union)
result_class=class_a | class_b
print(result_class)
# students common in both class
common_class=class_a & class_b
print(common_class)
# student only in class a
c_a=class_a-class_b
print(c_a)
# students who are in only one class
unique=class_a^class_b
print(unique)