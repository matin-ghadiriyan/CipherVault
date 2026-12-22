import argon2

class PasswordSecurity(argon2.PasswordHasher):
    def hash_password(self, password: str) -> str:
        return self.hash(password)
    def verify_password(self, password: str, hashed_password: str) -> bool:
        try:
            return self.verify(hashed_password, password)
        except (argon2.exceptions.VerifyMismatchError, argon2.exceptions.VerificationError):
            return False


Password = PasswordSecurity