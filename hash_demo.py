from werkzeug.security import generate_password_hash, check_password_hash

sample_password = "123456"
stored_hash = generate_password_hash("123456")

correct_result = check_password_hash(stored_hash, "123456")
wrong_result = check_password_hash(stored_hash, "wrong-password")

print(stored_hash)
print(correct_result)
print(wrong_result)