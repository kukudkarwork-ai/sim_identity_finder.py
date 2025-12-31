import phonenumbers
from phonenumbers import geocoder, carrier, timezone

number = "+918483054165"

# Parsing
phone = phonenumbers.parse(number)

# Country
print("Country:", geocoder.description_for_number(phone, "en"))

# Carrier
print("Carrier:", carrier.name_for_number(phone, "en"))

# Timezone
print("Timezone:", timezone.time_zones_for_number(phone))
