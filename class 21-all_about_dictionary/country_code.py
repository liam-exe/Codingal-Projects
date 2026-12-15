country_codes={'singapore':65,'india':91,'australia':25,'nepal':977}

print("The country code of India")
print(country_codes.get('india','The country code is not found.'))

print("The country code of Singapore")
print(country_codes.get('singapore','The country code is not found.'))

print("The country code of Japan")
print(country_codes.get('japan','The country code is not found.'))

print("The country code of Nepal")
print(country_codes.get('nepal','The country code is not found.'))