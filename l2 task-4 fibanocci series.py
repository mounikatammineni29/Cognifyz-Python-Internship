#level2 task 4 : fibanacci series
def feb(n):
    a,b=0,1
    i=1
    while i<=n:
        print(a,end=" ")
        a,b=b,a+b
        i+=1
    print()
n=int(input())
feb(n)