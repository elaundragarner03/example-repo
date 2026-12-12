
#========The beginning of the class==========
class Shoe:

    def __init__(self, country, code, product, cost, quantity):
        '''
        In this function, you must initialise the following attributes:
            ● country,
            ● code,
            ● product,
            ● cost, and
            ● quantity
        '''
        self.country = country
        self.code = code
        self.product = product
        self.cost = cost
        self.quantity = quantity

    def get_cost(self):
        return self.cost
        '''
        Add the code to return the cost of the shoe in this method.
        '''

    def get_quantity(self):
        return self.quantity
        '''
        Add the code to return the quantity of the shoes.
        '''

    def __str__(self): # How the shoe object prints when the print function is called on it
        return f"Country: {self.country}, Code: {self.code}, Product: {self.product}, Cost: {self.cost}, Quantity: {self.quantity}"
    
        '''
        Add a code to returns a string representation of a class.
        '''


#=============Shoe list===========
'''
The list will be used to store a list of objects of shoes.
'''
shoes_list = []


#==========Functions outside the class==============
'''
    This function will open the file inventory.txt
    and read the data from this file, then create a shoes object with this data
    and append this object into the shoes list. One line in this file represents
    data to create one object of shoes. You must use the try-except in this function
    for error handling. Remember to skip the first line using your code.
    '''
def read_shoes_data():
    with open("inventory.txt", "r") as file:
        next(file)  # Skip the header line
        for line in file:
            try:
                country, code, product, cost, quantity = line.strip().split(',')
                shoe = Shoe(country, code, product, float(cost), int(quantity))
                shoes_list.append(shoe)
            except ValueError as e:
                print(f"Error reading line: {line.strip()}. Error: {e}")

def capture_shoes():
    country = input("Enter the country: ")
    code = input("Enter the shoe code: ")
    product = input("Enter the product name: ")
    cost = float(input("Enter the cost: "))
    quantity = int(input("Enter the quantity: "))
    shoe = Shoe(country, code, product, cost, quantity)
    shoes_list.append(shoe)
    '''
    This function will allow a user to capture data
    about a shoe and use this data to create a shoe object
    and append this object inside the shoe list.
    '''

def view_all():
    for shoe in shoes_list:
        print(shoe)

        
    '''
    T`his function will iterate over the shoes list and
    print the details of the shoes returned from the __str__
    function. Optional: you can organise your data in a table format
    by using Python’s tabulate module.
    '''

def re_stock():
    if not shoes_list:
        print("No shoes available to restock.")
        return

    lowest_quantity_shoe = min(shoes_list, key=lambda shoe: shoe.quantity)

    print("Shoe with the lowest quantity:")
    print(lowest_quantity_shoe)

    user_request = input(" Would you like to restock this shoes? (Y/N: )").lower()

    if user_request == "y":
        additional_quantity = int(input("Enter the desired quantity to add: "))
        new_quantity = lowest_quantity_shoe.quantity + additional_quantity
        update_shoe_quantity(lowest_quantity_shoe, new_quantity)

        print(f"Updated quantity for {lowest_quantity_shoe.product}: {lowest_quantity_shoe.quantity}")

    elif user_request == "n":
        print("No changes made to the quantity.")
    else:
        print("Invalid input. Please enter 'Y' or 'N'.")

def update_shoe_quantity(shoe, new_quantity):

    '''
    This function will find the shoe object with the lowest quantity,
    which is the shoes that need to be re-stocked. Ask the user if they
    want to add this quantity of shoes and then update it.
    This quantity should be updated on the file for this shoe.
    '''

    with open("inventory.txt", "w") as file:
        file.write("Country,Code,Product,Cost,Quantity\n") # Write the header

        for current_shoe in shoes_list: # Stores the current shoe's value with the lowest quantity in the file
            if current_shoe.code == shoe.code:  # Check if the current shoe is the one being updated
                current_shoe.quantity = new_quantity  # Update the quantity in the object
            file.write(f"{current_shoe.country},{current_shoe.code},{current_shoe.product},{current_shoe.cost},{current_shoe.quantity}\n")
            

def search_shoe():

    '''
     This function will search for a shoe from the list
     using the shoe code and return this object so that it will be printed.
    '''

    shoe_code = input("Enter the code for the shoe you want to search: ")
    for shoe in shoes_list:
        if shoe.code == shoe_code:
            return shoe
        
    print("Shoe not found.")


def value_per_item():
    '''
    This function will calculate the total value for each item.
    Please keep the formula for value in mind: value = cost * quantity.
    Print this information on the console for all the shoes.
    '''

    for shoe in shoes_list:
        value = shoe.cost * shoe.quantity
        print(f"For {shoe.product}, the total value is: {value:.2f}")


def highest_qty():
    '''
    Write code to determine the product with the highest quantity and
    print this shoe as being for sale.
    '''

    highest_quantity_shoe= max(shoes_list, key=lambda shoe: shoe.quantity)
    print(f"{highest_quantity_shoe.product} is on sale!")
    print(highest_quantity_shoe)

read_shoes_data()


#==========Main Menu=============
'''
Create a menu that executes each function above.
This menu should be inside the while loop. Be creative!
'''
while True:
    print("Welcome to the Shoe Inventory Management System!")
    print("1. View all shoes")
    print("2. Add a new shoe")
    print("3. Restock a shoe")
    print("4. Search for a shoe by code")
    print("5. Calculate value per item")
    print("6. Show shoe with highest quantity")
    print("7. Exit")

    choice = input("Please select an option from the main menu (1-7): ")

    if choice == "1":
        print("Viewing all shoes: ")
        view_all()

    elif choice == "2":
        capture_shoes()
        print("New shoe added successfully.")
    elif choice == "3":
        re_stock()
    elif choice == "4":
        shoe = search_shoe()
        if shoe:
            print(shoe)
    elif choice == "5":
        value_per_item()
    elif choice == "6":
        highest_qty()
    elif choice == "7":
        print("Exiting the program. Goodbye!")
        break
    else:
        print("Invalid choice. Please select a valid option from the menu.")
