from colorama import Fore
special_char={"!","@", "#", "$", "%"}
password=input("Please Enter your Password: ")




def check_password_strength(password):
    password_len=len(password)
    password_set=set(password)
    password_special=password_set.intersection(special_char)
    if password_len < 8:
        print(f"{Fore.RED}Password does not Match the criteria (less than 8 characters)")
        return False
    if not any( a.isupper() for a in password):
        print(f"{Fore.RED}Password does not Match the criteria (Does not contain upper case)")
        return False
    if not any( a.islower() for a in password):
        print(f"{Fore.RED}Password does not Match the criteria (Does not contain lower case)")
        return False
    if not any( a.isdigit() for a in password):
        print(f"{Fore.RED}Password does not Match the criteria (Does not contain numeric value)")
        return False
    if not password_special:
        print(f"{Fore.RED}Password does not Match the criteria (Does not contain Special character)")
        return False
    return True
  
   
out=check_password_strength(password)
if out: print (f"{Fore.GREEN}Password is Valid..!!")