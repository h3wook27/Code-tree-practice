H, W = input().split()
h = int(H)
w = int(W)
b = (10000*w)//(h*h)
print(b)
if b>=25:
    print("Obesity")