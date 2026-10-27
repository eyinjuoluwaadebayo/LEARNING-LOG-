def odd_even (x):
	if x % 2 == 0:
		return  ("even")
	elif x % 2 != 0:
		return ("odd")
x = int(input("what is x? "))
results = odd_even(x)
print (results )
