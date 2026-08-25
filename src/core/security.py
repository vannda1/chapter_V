import time
from passlib.context import CryptContext

# បង្កើត CryptContext ដោយកំណត់ rounds 
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(password: str) -> str:

  return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
  """ផ្ទៀងផ្ទាត់ Password ធម្មតាជាមួយ Hash Password"""
  return pwd_context.verify(plain_password, hashed_password)


def needs_rehash(hashed_password: str) -> bool:
  """ពិនិត្យមើលថាតើ Hash Password ត្រូវការ Update rounds ថ្មីដែរឬទេ"""
  return pwd_context.needs_update(hashed_password)


# ==========================================
# កូដសម្រាប់ធ្វើតេស្តវាស់ម៉ោង (Benchmark)
# ==========================================
if __name__ == "__main__":
  test_password = "MySuperSecretPassword123"
  test_rounds_list = [4, 12, 16]

  print("--- លទ្ធផលវាស់ម៉ោង hash_password() ---")
  for r in test_rounds_list:
    # បង្កើត Context បណ្តោះអាសន្នសម្រាប់rounds នីមួយៗ
    custom_pwd_context = CryptContext(
        schemes=["bcrypt"], bcrypt__rounds=r, deprecated="auto"
    )

    start_time = time.perf_counter()
    # ធ្វើការ Hash 1 ដង
    custom_pwd_context.hash(test_password)
    end_time = time.perf_counter()

    elapsed_time = (end_time - start_time) * 1000  # បំប្លែងជា មីលីវិនាទី(ms)
    print(f"Rounds: {r:2d} | ប្រើពេល: {elapsed_time:.4f} ms")