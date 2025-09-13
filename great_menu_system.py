def scan_network():
	print("scanning the network for device")
	print("admin logged out at 12:30am")
	print("unauthorised acces attempt")
	print("fire wall status: ACTIVE")
def view_logs():
	print("great")
	print("blaze")
	print("gold")
def exit_program():
	print("exiting...good bye")
	exit()
def show_menu():
	print("1. MENU SYSTEM")
	print("2. SCAN NETWORK ")
	print("3. EXIT")
while true:
	show_menu()
	choice = input("slect an option(1 - 3)")
	if choice == "1":
		scan_network()
	elif chioce == "2":
		view_logs()
	elif chioce == "3":
exit_program()


else:
	print("you chose an invalid option, please try again later")
