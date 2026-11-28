def decrypt(message, shift):
    message = input("Enter message to decrypt: ")
    shift = int(input("Enter key: "))
    result = "" 
    for letter in message:
        new_ord = (ord(letter) - ord("A") - shift) % 26 + ord("A")
        result += chr(new_ord)
    print(result)
    #print(message.upper())
decrypt("",0)