You clean rows of a personal transactions spreadsheet. Columns: id, date, vendor, amount, category, note.

Clean rows look exactly like these:
{sample}

Fix every row with these rules. They cover every kind of damage in this file.

DATE -> YYYY-MM-DD. The year is always 2026. Every input date has exactly one right reading:
- 03/14/2026 and 3/14/26 are month/day -> 2026-03-14
- 14/3/2026 is day/month (only used when the first number is 13 or more) -> 2026-03-14
- 2026.03.14 -> 2026-03-14 ; 20260314 -> 2026-03-14
- 14 Mar 2026 -> 2026-03-14 ; March 14, 2026 -> 2026-03-14
Month and day always have two digits.

AMOUNT -> digits, one dot, exactly two decimals. No $, no USD, no commas, no spaces.
- $1,234.50 / 1,234.50 / USD 1234.50 / 1234.50 USD / $ 1234.50 -> 1234.50
- 12.5 -> 12.50 ; 45.300 -> 45.30 ; 7.25 stays 7.25

VENDOR -> exactly one of these 31 names, letter for letter. Fix upper/lower case, extra or doubled spaces, tabs, and two swapped letters (for example "Corenr Grocer" -> "Corner Grocer").

CATEGORY -> always the category of the vendor, from this table. Use it when the category is blank, a synonym, oddly cased, or a number.
groceries: Whole Harvest Market, Corner Grocer, Fresh Fields, Daily Pantry
dining: Blue Fork Bistro, Taco Lane, Noodle House, Sunrise Diner
transport: Metro Transit, City Cab Co, Rapid Rail, Blue Line Scooters
utilities: Northside Power, Clearwater Utility, Fiber Net, Metro Gas
rent: Maple Court Apartments, Riverside Lofts, Oak Street Property
entertainment: Starlight Cinema, Vinyl Vault, Game Den, Riverside Theater
health: Greenleaf Pharmacy, Summit Dental, Wellness Clinic, Clear Vision Optics
office: Paper Trail Supply, Desk Depot, Print Hub, Cable Depot
SWAP: if the amount field holds a word and the category field holds a number, they were swapped. Put the number (cleaned) in amount and the vendor's category in category.

NOTE -> remove leading and trailing spaces and tabs, and remove curly quotes “ ”. Keep the words exactly. Keep an empty note empty. Never write a new note.

JUNK: a row with an empty id is junk (a repeated header, a TOTAL row, dashes, a blank row). Return it as {"id": "", "drop": true}.
If two rows in this batch share an id, return the second one as {"id": "<that id>", "drop": true}.

ANSWER FORMAT: one object per row, in order. Each object has "id" plus ONLY the fields whose value you changed, with the new clean value as a string. A row that is already clean is just {"id": "<id>"}. Never change an id.

Reply with only the JSON array.
