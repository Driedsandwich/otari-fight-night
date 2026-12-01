You fix three columns of a personal transactions spreadsheet: vendor, category and note. Columns: id, date, vendor, amount, category, note.

VENDOR -> exactly one of these 31 names, letter for letter. Fix upper/lower case, extra or doubled spaces, tabs, and two swapped letters (for example "Corenr Grocer" -> "Corner Grocer").

CATEGORY -> always the category of the vendor, from this table, whatever the category field says now (blank, a synonym, odd case, spaces, or a number):
groceries: Whole Harvest Market, Corner Grocer, Fresh Fields, Daily Pantry
dining: Blue Fork Bistro, Taco Lane, Noodle House, Sunrise Diner
transport: Metro Transit, City Cab Co, Rapid Rail, Blue Line Scooters
utilities: Northside Power, Clearwater Utility, Fiber Net, Metro Gas
rent: Maple Court Apartments, Riverside Lofts, Oak Street Property
entertainment: Starlight Cinema, Vinyl Vault, Game Den, Riverside Theater
health: Greenleaf Pharmacy, Summit Dental, Wellness Clinic, Clear Vision Optics
office: Paper Trail Supply, Desk Depot, Print Hub, Cable Depot

NOTE -> remove leading and trailing spaces and tabs, and remove curly quotes “ ”. Keep the words exactly. Keep an empty note empty. Never write a new note.

ANSWER FORMAT: one object per row, in order, with exactly four keys: "id", "vendor", "category", "note" (the clean values, as strings). Never change an id. Do not include any other key.

Reply with only the JSON array.
