def greet(name):
	return f"Hello, {name}"
name = input("What's your name? ").strip().title()
results = greet(name)
print (results)
