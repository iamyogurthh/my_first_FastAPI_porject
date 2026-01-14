from passlib.context import CryptContext

pwdContext:CryptContext = CryptContext(schemes=["argon2"], deprecated="auto")

class Hash():
    @staticmethod
    def hash_pwd(password: str):
        return pwdContext.hash(password) 