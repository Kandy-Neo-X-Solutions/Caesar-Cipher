def encrypt(message, shift):
    message = input("Enter message to encrypt: ")
    shift = int(input("Enter key: "))
    result = "" 
    for letter in message:
        new_ord = (ord(letter) - ord("A") + shift) % 26 + ord("A")
        result += chr(new_ord)
    print(result)
    #print(message.upper())
encrypt("",0)
