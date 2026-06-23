# While and for loops
# While loops

# x=0
# while(x<5):
#     print(x)
#     x=x+1

#  For loops
#  for x in range(5,10):
#     print(x)

#array
days = ["mon","tue","wed","thu","fri","sat","sun"]
for d in days:
    # if(d=="fri"):break loops stops
    if(d=="fri"):continue #skips friday
    print(d)