import os
from functions.get_file_contents import get_file_contents

def test_get_file_contents():
    result = get_file_contents("calculator", "lorem.txt")
    print(result)

    result = get_file_contents("calculator", "main.py")
    print(result)

    result = get_file_contents("calculator", "pkg/calculator.py")
    print(result)

    result = get_file_contents("calculator", "/bin/cat")
    print(result)

    result = get_file_contents("calculator", "pkg/does_not_exist.py")
    print(result)

if __name__ == "__main__":
    test_get_file_contents()