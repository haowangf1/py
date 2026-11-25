#模式匹配
age =  15
match age:
    case 15|20|59:
        print("age is 15 or 20 or 59")
    case x if x<20:           #先赋值age给x，然后判断x是否小于20
        print("age is less than 20")
    case 10:
        print("age is 10")
    case 15:
        print("age is 15")
    case _:                  #_表示通配符，匹配所有情况
        print("age is not 10 or 15")


#匹配list
args = ["vs","vscode","vim"]
match args:
    case ["vs"]:#匹配list中只有一个元素且为"vs"
        print("args is vs")
    case ["vs","vscode"]:#匹配list中有两个元素且为"vs"和"vscode"
        print("args is vs and vscode")
    case ["vs", file, *files] :#*files表示匹配剩余的所有元素，file表示匹配第二个元素且赋值给这个变量
            print("args is vs and file and files")
    case ["vs", format, "vim"] if format == "vscode":#匹配list中有三个元素且第一个元素为"vs"，第二个元素为"vscode"，第三个元素为"vim"
        print("args is vs and vscode and vim")
    
