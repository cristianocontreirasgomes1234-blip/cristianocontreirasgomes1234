
import secrets
import string

def All_generate_password(qtd):

    characters =  {
      
      'digits': string.digits,
      'letters':string.ascii_letters,
      'symbols':string.punctuation,

     }

    generate_password= characters['digits'] + characters['letters'] + characters['symbols']

    create_password = ''.join(secrets.choice(generate_password) for i in range(qtd))

    return create_password

def generate_password_with_digits(qtd):
    characters =  {
      
      'digits': string.digits,
      'letters':string.ascii_letters,
      'symbols':string.punctuation,

     }

    generate_password= characters['digits']

    create_password = ''.join(secrets.choice(generate_password) for i in range(qtd))

    return create_password

def generate_password_with_letters(qtd):
    characters =  {
      
      'digits': string.digits,
      'letters':string.ascii_letters,
      'symbols':string.punctuation,

     }

    generate_password= characters['letters']

    create_password = ''.join(secrets.choice(generate_password) for i in range(qtd))

    return create_password

def generate_password_with_digits_and_letters(qtd):
    characters =  {
      
      'digits': string.digits,
      'letters':string.ascii_letters,
      'symbols':string.punctuation,

     }

    generate_password= characters['digits'] + characters['letters']

    create_password = ''.join(secrets.choice(generate_password) for i in range(qtd))

    return create_password



