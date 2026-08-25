from pyscript import display

x = "Year" #string
y = 2025 #integer
z = 3.14 #float
a = True #boolean
b = ['Student1', 'Student2', 'Student3',] #list
c = (1,2,3) #tuple
d = {1,2,3} #set
e = {'emerald', 'ruby', 'sapphire',} #set with string
f = {
     "name": "Lynnie"
     "age": "14"
     "description": "not that innocent"
} #dictionary

display('The date type of x is', type(x), target="div1")
# display output in div
display(type(y), target="div1")
display(type(z), target="div1")
display(type(a), target="div1")
display(type(b), target="div1")
display(type(c), target="div1")
display(type(d), target="div1")
display(type(e), target="div1")
display(type(f), target="div1")
display(type(f), target="div1")
display(f["name"], f["description"])