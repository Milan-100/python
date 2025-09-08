def myFun(**kwargs):
	for key, value in kwargs.items():
		print(key," = ",value)


# Driver code
myFun(first='Geeks', mid='for', last='Geeks')
