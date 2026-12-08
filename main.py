
import random

tops = ["Vintage Tee", "Silk Shirt", "Hoodie"]
bottoms = ["Denim Jeans", "Cargo Pants", "Black Shorts"]

my_top = random.choice(tops)
my_bottom = random.choice(bottoms)

print(f"Outfit: {my_top} + {my_bottom}")
# APP: Virtual Stylist
# ---------------------

# 1. Import the random library
import random

# 2. Define my closet (Lists of clothes)
tops = ["Vintage Tee", "Silk Shirt", "Hoodie"]
bottoms = ["Denim Jeans", "Cargo Pants", "Black Shorts"]
shoes = ["Sneakers", "Boots", "Sandals"]

# 3. Pick a random top
my_top = random.choice(tops)

# 4. Pick a random bottom
my_bottom = random.choice(bottoms)

# 5. Pick random shoes
my_shoes = random.choice(shoes)

# 6. Show the user the outfit
print(f"Outfit: {my_top} + {my_bottom} + {my_shoes}")
