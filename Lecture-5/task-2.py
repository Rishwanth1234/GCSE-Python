# Text to morse Code convertor: 
# 1. convert the character to morse convertor into text to morse code convertor 
#  i.e, it should be able to convert all the characters inside a text/string 
# every character morse code should be seperated by space 
# ex: hello
# .... . .-.. .-.. ---

# whenever you encounter a invalid character just print following message 
# Invalid character encountered: # ..
phrase = input("Enter phrase or text: ").lower().strip()
morse = " " 
for character in phrase:
    match character: 
        case 'a': 
            morse += "·–"
        case 'b': 
            morse += "–···"
        case 'c':
            morse += "–·–·"
        case 'd':
            morse += "–··"
        case 'e': 
            morse += "·"
        case 'f': 
            morse += "··–·"
        case 'g': 
            morse += "––·"
        case 'h': 
            morse += "····"
        case 'i': 
            morse += "··"
        case 'j': 
            morse += "·–––"
        case 'k': 
            morse += "–·–"
        case 'l': 
                morse +="·–··"
        case 'm': 
                morse += "––"
        case 'n': 
                morse += "–·"
        case 'o': 
                morse += "–––"
        case 'p': 
                morse += "·––·"
        case 'q': 
            morse += "––·–"
        case 'r': 
            morse += "·–·"
        case 's': 
            morse += "···"
        case 't': 
            morse += "–"
        case 'u': 
            morse += "··–"
        case 'v':
            morse += "···–"
        case 'w': 
            morse += "·––"
        case 'x': 
            morse += "–··–"
        case 'y': 
            morse += "–·––"
        case 'z': 
            morse += "––··"
        case ' ' :
            morse += "/"
        case _: 
            print("Invalid digit..")
    morse += " "
print("morses:",morse.title())



# Text to morse Code convertor: 
# 1. convert the character to morse convertor into text to morse code convertor 
#  i.e, it should be able to convert all the characters inside a text/string 
# every character morse code should be seperated by space 
# ex: hello
# .... . .-.. .-.. ---

# whenever you encounter a invalid character just print following message 
# Invalid character encountered: # ..



