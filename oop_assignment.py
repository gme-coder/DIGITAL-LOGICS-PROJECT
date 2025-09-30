def convert_number():
    # Prompt the user for input
    number = input("Enter a number: ")
    base = input("Enter the base (decimal/binary/octal/hex): ").lower()

    try:
        # Convert the input number into decimal first
        if base == "decimal":
            decimal_value = int(number, 10)
        elif base == "binary":
            decimal_value = int(number, 2)
        elif base == "octal":
            decimal_value = int(number, 8)
        elif base == "hex":
            decimal_value = int(number, 16)
        else:
            print("Error: Invalid base. Choose 'decimal', 'binary', 'octal', or 'hex'.")
            return

        # Now print conversions
        print("\nConversions:")
        print("Decimal:", decimal_value)
        print("Binary:", bin(decimal_value)[2:])
        print("Octal:", oct(decimal_value)[2:])
        print("Hexadecimal:", hex(decimal_value)[2:].upper())

    except ValueError:
        print("Error: Invalid number for the given base.")


# Run the program
convert_number()

