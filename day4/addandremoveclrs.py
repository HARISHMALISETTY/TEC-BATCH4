clrs=['red','green','orange','blue','black','white']
print(f"""operations to be perform:
        --------------------------
        1.adding
        2.removing
            """)
choice=int(input('Enter choice: '))
if choice==1:
    print("user wants to perfrom adding")
    value=input('Enter a clr to be added: ').lower()
    if value in clrs:
        print("clr is already available")
    else:
        clrs.append(value)
        print("new color added")
        print(f"new list of clrs is {clrs}")
elif choice==2:
    print("user want to perform removing")
    value=input('Enter a color to be removed : ').lower()
    if value not in clrs:
        print("clr is not available to remove")
    else:
        clrs.remove(value)
        print("clr is removed")
        print(f"new list of clrs is {clrs}")
else:
    print("invalid option")