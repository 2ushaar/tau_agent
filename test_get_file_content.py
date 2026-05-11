from functions.get_file_content import get_file_content

def test():
    # Test lorem.txt (verify length and truncation message without printing full content)
    result_lorem = get_file_content("calculator", "lorem.txt")
    print("Result for 'lorem.txt' (length & truncation check):")
    print(f"Length of result: {len(result_lorem)}")
    print(f"Ends with expected truncation message: {result_lorem.endswith('[...File \"lorem.txt\" truncated at 10000 characters]')}")
    print(f"Truncation suffix preview: {result_lorem[-100:]}")
    print()

    # Test main.py
    print("Result for 'main.py':")
    result_main = get_file_content("calculator", "main.py")
    print(result_main)
    print()

    # Test pkg/calculator.py
    print("Result for 'pkg/calculator.py':")
    result_calc = get_file_content("calculator", "pkg/calculator.py")
    print(result_calc)
    print()

    # Test /bin/cat
    print("Result for '/bin/cat':")
    result_cat = get_file_content("calculator", "/bin/cat")
    print(result_cat)
    print()

    # Test pkg/does_not_exist.py
    print("Result for 'pkg/does_not_exist.py':")
    result_not_exist = get_file_content("calculator", "pkg/does_not_exist.py")
    print(result_not_exist)
    print()

if __name__ == "__main__":
    test()
