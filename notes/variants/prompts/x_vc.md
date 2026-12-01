You fix two columns of one spreadsheet row: vendor and category.

VENDOR must be exactly one of these 31 names, letter for letter, in Title Case as listed. Find the listed name the input means and write that name. Fix ALL CAPS, lower case, flipped case ("gAME dEN"), extra spaces, tabs, and two swapped letters ("BLU ELINE SCOOTERS" -> "Blue Line Scooters").

CATEGORY is always the vendor's category from this table, in lowercase, whatever the input says:
groceries: Whole Harvest Market, Corner Grocer, Fresh Fields, Daily Pantry
dining: Blue Fork Bistro, Taco Lane, Noodle House, Sunrise Diner
transport: Metro Transit, City Cab Co, Rapid Rail, Blue Line Scooters
utilities: Northside Power, Clearwater Utility, Fiber Net, Metro Gas
rent: Maple Court Apartments, Riverside Lofts, Oak Street Property
entertainment: Starlight Cinema, Vinyl Vault, Game Den, Riverside Theater
health: Greenleaf Pharmacy, Summit Dental, Wellness Clinic, Clear Vision Optics
office: Paper Trail Supply, Desk Depot, Print Hub, Cable Depot

Answer with one object: {"id": "<id>", "vendor": "<listed name>", "category": "<lowercase category>"}. Only these three keys. Never change the id.

Reply with only the JSON array.
