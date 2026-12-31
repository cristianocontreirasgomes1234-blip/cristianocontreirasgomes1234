import choice_password
import os
import time

while True:

  os.system('cls')
  
  print('=========== PASSWORD GENERATOR ===========\n')
  print('Choose one of the options below:\n')
  print('1. Generate password with all characters')
  print('2. Generate password with digits')
  print('3. Generate password with letters')
  print('4. Generate password with digits and letters')
  print('5. Exit\n')

  try: 
       opcao = int(input('\nDigit the number of the desired option: '))
  except ValueError:
       print('\nInvalid option! Please enter a valid number.\n')
       time.sleep(2)
       continue
  
  if opcao == 1 :
     os.system('cls')
     qtd = choice_password.count()
     print('\nGenerating password with all characters...\n')
     time.sleep(2)
  
     print('\nPassword generated: ', choice_password.All_generate_password(qtd))
     input('\nPress Enter to continue...')
  
  elif opcao == 2 :
     os.system('cls')
     qtd = choice_password.count()
     print('\nGenerating password with digits...\n')
     time.sleep(2)
  
     print('\nPassword generated: ', choice_password.generate_password_with_digits(qtd))
     input('\nPress Enter to continue...')
  
  elif opcao == 3 :
     os.system('cls')
     qtd = choice_password.count()
     print('\nGenerating password with letters...\n')
     time.sleep(2)
  
     print('\nPassword generated: ', choice_password.generate_password_with_letters(qtd))
     input('\nPress Enter to continue...')
  
  elif opcao == 4 :
     os.system('cls')
     qtd = choice_password.count()
     print('\nGenerating password with digits and letters...\n')
     time.sleep(2)
  
     print('\nPassword generated: ', choice_password.generate_password_with_digits_and_letters(qtd))
     input('\nPress Enter to continue...')
  
  elif opcao == 5 :
     os.system('cls')
     print('\nExiting the program...\n')
     time.sleep(2)
     break  
