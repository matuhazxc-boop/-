class UserAccount:
    def __init__(self, username, email, password):
        self.username = username
        self.email = email
        self.__password = password

    def set_password(self, new_password):
        self.__password = new_password
        print("Пароль изменен")

    def check_password(self, password):
        return password == self.__password


user = UserAccount("ivan", "ivan@mail.ru", "12345")
print("Проверка пароля '12345':", user.check_password("12345"))
print("Проверка пароля 'wrong':", user.check_password("wrong"))

user.set_password("newpass")
print("Проверка нового пароля 'newpass':", user.check_password("newpass"))