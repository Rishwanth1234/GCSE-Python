character = input("Character: ").lower()
morse = "" 
match character: 
    case 'a': 
        morse += " ·–"
    case 'b': 
        morse += " –···"
    case 'c':
        morse += " –·–·"
    case 'd':
        morse += "  –·· "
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
            morse += "·–··"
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
                 morse += " –··–"
    case 'y': 
                 morse += "–·––"
    case 'z': 
                 morse += "––··"
    
    case _: 
        print("Invalid digit..")
print("morses:",morse.title())