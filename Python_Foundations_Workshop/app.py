num = 3.141 #global scope
print(num)

#white dot at the top means not saved

def funcy_power():
    num = 22    #local scope
    print(num)
    return "hello"

print((funcy_power()))

"""
repl is quick access to python, you can experiment it 
blank repl command line is "python"
python -i app.py (we can load the file into a repl, handy environment)

procedural means line by line

command + forward slash comment out

accessing global variable in local is not a good practice keep variables inside of a scope

On VS studio if a file is changed inside git repo VS Studio will tag the file with M
""
