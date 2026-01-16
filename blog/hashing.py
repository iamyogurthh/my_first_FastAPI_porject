from passlib.context import CryptContext

pwdContext:CryptContext = CryptContext(schemes=["argon2"], deprecated="auto")

class Hash():
    @staticmethod
    def hash_pwd(password: str):
        return pwdContext.hash(password) 

    @staticmethod
    def verify(hashed_password, plain_password) -> bool:
        return pwdContext.verify(plain_password, hashed_password)