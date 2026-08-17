import subprocess

from subprocess import Popen

user_input = input("Enter something: ")

subprocess.run(user_input, shell=True)

result = eval(user_input)

print(result)