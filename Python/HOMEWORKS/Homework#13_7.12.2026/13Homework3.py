#3

def draw_line(len, direction, symbol):
    if direction == "horizontal":
        line = ""
        for i in range(len):
            line = line + symbol
        print(line)
    
    elif direction == "vertical":
        for i in range(len):
            print(symbol)
    
draw_line(6, "horizontal", "*")
draw_line(4, "vertical", "#")