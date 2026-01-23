import sys

if len(sys.argv) == 1:
    sys.exit()

try:
    n = int(sys.argv[1])
except ValueError:
    print("AssertionError: argument is not an integer")

if len(sys.argv) != 2:
    print("AssertionError: more than one argument is provided")
    sys.exit(1)


n = int(sys.argv[1])
if n >= 0:
    print("I'm Even.")
else:
    print("I'm Odd.")
