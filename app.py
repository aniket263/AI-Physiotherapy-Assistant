print("=" * 40)
print(" AI Physiotherapy Assistant ")
print("=" * 40)

print("1. Bicep Curl Counter")
print("2. Squat Counter")
print("3. Shoulder Raise Counter")

choice = input("\nEnter your choice (1/2/3): ")

if choice == "1":

    exec(open("main.py").read())

elif choice == "2":

    exec(open("knee_counter.py").read())

elif choice == "3":

    exec(open("shoulder_counter.py").read())

else:

    print("Invalid Choice")