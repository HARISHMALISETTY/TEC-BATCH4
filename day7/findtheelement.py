x=[15,25,5,9,12,34,23]
find_element=12


for i in range(len(x)):
    if x[i]==find_element:
        print(f"element found at {i}")
        break
"""
linear search is one of the simplest searching 
algorithms.we start from the first element, 
compare it with the target,and continue 
checking one by one until we find the element
or reach end of the list.
Here we dont need to sort the list.
"""