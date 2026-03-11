from functions.get_files_info import get_files_info
import os

def test_get_files_info():
    #Test generic output
    result = get_files_info("calculator", ".")
    print(result)
    
    result = get_files_info("calculator","pkg")
    print(result)

    result = get_files_info("calculator","/bin")
    print(result)

    result = get_files_info("calculator","../")
    print(result)


if __name__ == "__main__":
    test_get_files_info()