text = input("Enter the spoken text: ")

words = len(text.split())

print("Number of words:", words)

if words >= 15:
    print("Score: 10/10")
elif words >= 10:
    print("Score: 8/10")
elif words >= 5:
    print("Score: 5/10")
else:
    print("Score: 2/10")