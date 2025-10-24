import phonenumbers

number1 = 'enter number'
number2 = '+enter number'
number3 = '+enter number'

from phonenumbers import geocoder
atakan = phonenumbers.parse(number1)
mete = phonenumbers.parse(number2)
tolga = phonenumbers.parse(number3)
print("Atakan :")
print(geocoder.description_for_number(atakan,'tr'))

from phonenumbers import carrier
atakan = phonenumbers.parse(number1)
print(carrier.name_for_number(atakan,'tr'))

from phonenumbers import timezone
atakan = phonenumbers.parse(number1)
print(timezone.time_zones_for_number(atakan))

print()
print("Mete")
print(geocoder.description_for_number(mete,'tr'))
print(carrier.name_for_number(mete,'tr'))
print(timezone.time_zones_for_number(mete))
print()
print("Tolga")
print(geocoder.description_for_number(tolga,'tr'))
print(carrier.name_for_number(tolga,'tr'))
print(timezone.time_zones_for_number(tolga))