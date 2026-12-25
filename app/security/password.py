from ..exceptions import YourDataIsNone
import argon2

class PasswordSecurity(argon2.PasswordHasher):
    def __init__(self):
        super().__init__(time_cost=2, memory_cost=2**16, parallelism=2, hash_len=32, salt_len=16)
    def hash_password(self, password: str) -> str:
        return self.hash(password)
    def verify_password(self, password: str | None, hashed_password: str) -> bool:
        try:
            if not password:
                raise YourDataIsNone("password")
            return self.verify(hashed_password, password)
        except (argon2.exceptions.VerifyMismatchError, argon2.exceptions.VerificationError):
            return False


Password = PasswordSecurity