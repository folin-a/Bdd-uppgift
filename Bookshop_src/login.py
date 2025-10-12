from datetime import datetime, timedelta

class User:
    def __init__(self, name, password):
        self.name = name
        self.password = password
        self.failed_attempts = 0
        self.last_fail = 0

class UserManager:
    def __init__(self):
        self.users = list()

    def find_user(self, name):
        for user in self.users:
            if user.name == name:
                return user

    def login(self, name, password):
        if name == "":
            return (None, "Vänligen fyll i en e-postaddress")
        if password == "":
            return (None, "Vänligen fyll i ett lösenord")
        #Ser om användaren finns i listan och justerar email till små bokstäver
        user = self.find_user(name.lower())
        if user == None:
            return (None, "Det finns ingen användare med den e-mailadressen")
        #Vid 3 misslyckade inloggningsförsök spärra funktion i 10 minuter för den användaren
        if user.failed_attempts >= 3 and datetime.now() < user.last_fail + timedelta(minutes = 10):
            return (None, "För många misslyckade försök - försök igen om 10 minuter")
        if user.password != password:
            #Om inloggningsförsöker misslyckas - räkna upp försök med 1
            user.failed_attempts += 1
            #Sätter tid till tredje inloggningsförsöket om det misslyckas
            user.last_fail = datetime.now()
            return (None, "Felaktiga inloggningsuppgifter")
        user.failed_attempts = 0
        return "some_session_token", None

    def register(self, name, password):
        user = self.find_user(name.lower())
        if user != None:
            return False
        self.users.append(User(name, password))
        return True
        
    def deregister(self, name):
        user = self.find_user(name.lower())
        if user == None:
            return False
        self.users.remove(user)
        return True
