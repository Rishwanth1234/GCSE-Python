# version-1: 
# write a program which take morse code (single character) and prints its respective text / english character 
# sample input: 
# Enter morse code: ....

# sample output: 
# Character: h 

# sample input: 
# Enter morse code: . 

# sample output: 
# Character: e 

morse_character = input("Enter morse character: ").strip()
character =""
match morse_character:
    case "·–":
        character += "a"
    case "–···" :
        character += "b"
    case "–·–·":
        character += "c"
    case "–··":
        character += "d"
    case "·":
        character += "e"
    case  "··–·":
        character += "f"
    case "––·":
        character += "g"
    case "····":
        character += "h"
    case "··":
        character += "i"
    case "·–––":
        character += "j"
    case "–·–":
        character += "k"
    case "·–··":
        character += "l"
    case "––":
        character += "m"
    case "–·":
        character += "n"
    case "–––":
        character += "o"
    case"––·–":
        character += "p"
    case "·–·":
        character += "r"
    case "···":
        character += "s"
    case  "–":
        character += "t"
    case "··–":
        character += "u"
    case "··–":
        character += "v"
    case  "···–" :
        character += "w"
    case "·––":
        character += "x"
    case :
        character += "y"
    case :
        character += "z"
    



