name = input("What's your name? \n")
color=input('And your favorite color?: \n')

with open('example.txt', 'w') as file:
    file.write(f"{name} created this file \n")
    file.write(f"and the favorite color is: {color}. \n")