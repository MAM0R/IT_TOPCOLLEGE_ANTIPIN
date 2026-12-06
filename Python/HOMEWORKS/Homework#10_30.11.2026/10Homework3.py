#3

def draw_square(size, symbol, b_is_filled):
    lines = []
    for i in range(size):
        if b_is_filled == True or i == 0 or i == size - 1:
            lines.append(symbol * size)
        else:
            lines.append(symbol + " " * (size - 2) + symbol)
    
    return "\n".join(lines)

print(draw_square(5, "*", True))

print("------------")

print(draw_square(5, "*", False))