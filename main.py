#  4272026--- DEF - defining a function
# the parents of functions contain passed in information
# def main():
#     # print('Testing Main Function')
#     raise Exception ('Error testing')


#  This variable contains the path to contact file
contact_file = 'data/contact.txt'

def add_contacts():
    #  Get user input function
    name = input("Enter the Contact's name: ")
    phone = input("Enter the  Contact's phone number: ")
    
    # open the file as fand using a- append mode(to add),  open the file 'with'is the file object and write to it
    with open(contact_file, 'a') as f:
        f.write(f'{name}:{phone}\n')
    
    #  Print statement to let the user know the contact was added successfully
    print(f'{name} has been added to contact successfully!')
    
def view_contacts():
    try:
        with open(contact_file, 'r') as f:
            contacts = f.readlines()
            
            #  If contacts file exists but still empty 
            if not contacts:
                print('Your contact list is empty')
            else:
                print('Contact List:')
            for contact in contacts:
                print(contact,end =' ')
    # print('view contacts')
    #  is if file does not exist 
    except FileNotFoundError:
        raise FileNotFoundError('Your contact list is empty.')
def main():
    # While loop will run until condition runs false
    # condition 'True', so loop will run forever until we say stop
  while True:
    print('\nWelcome to the Main Function!')
    print('\nContact List Application:')
    print('1. Add Contact')
    print('2. View Contacts')
    print('3. Quit')
    choice = input('Enter your choice: ')
    
    # If choice is  1, we will add a contact, else if choice is 2, we will view contacts, else if choice is 3, we will quit the application

    if choice == '1':
        add_contacts()
    elif choice == '2':
        view_contacts()
    elif choice == '3':
        print('Goodbye')
        break
    else:
        print ('Invalid choice, please try again')

# To run a function: invoking,executing , running

# THis specific lines of code makes sure the function is NOT run upon import
# Only run upon calling , not run upon import within another page
if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"❌ Error: {e}")