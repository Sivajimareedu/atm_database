from database.ministatement import MiniStatement

#mini statement
def ministatement(account:int):
    ministatement_obj = MiniStatement()
    transactions = ministatement_obj.get_ministatement(account_no=account)
    if type(transactions) == list:
        for trans in transactions:
            print(f"Transaction ID: {trans[0]} - date: {trans[4]} \
                    - Type: {trans[2]} - Amount: {trans[3]}")
    else:
        print(transactions)
    return True
    
#logout function definition
def logout():
    print("User successfully logout")
    exit()