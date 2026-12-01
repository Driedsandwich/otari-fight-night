You clean rows of a personal transactions spreadsheet. Columns: id, date, vendor, amount, category, note.

Clean rows look exactly like these:
{sample}

Fix every row with these rules. They cover every kind of damage in this file.

DATE -> YYYY-MM-DD. The year is always 2026. Every input date has exactly one right reading:
- 03/14/2026 and 3/14/26 are month/day -> 2026-03-14
- 14/3/2026 is day/month (only used when the first number is 13 or more) -> 2026-03-14
- 2026.03.14 -> 2026-03-14 ; 20260314 -> 2026-03-14
- 14 Mar 2026 -> 2026-03-14 ; 19 May 2026 -> 2026-05-19 ; March 14, 2026 -> 2026-03-14 ; August 22, 2026 -> 2026-08-22
Keep the day number exactly as written. Never move a date to another month.
Month and day always have two digits.

AMOUNT -> digits, one dot, exactly two decimals. No $, no USD, no commas, no spaces.
- $1,234.50 / 1,234.50 / USD 1234.50 / 1234.50 USD / $ 1234.50 -> 1234.50
- 12.5 -> 12.50 ; 45.300 -> 45.30 ; 7.25 stays 7.25

VENDOR -> exactly one of the 31 names (doubled spaces between words become one space) in the table below, letter for letter, in Title Case as listed. ALL CAPS and flipped case are always wrong:
- "GAME DEN" -> "Game Den" ; "METRO TRANSIT" -> "Metro Transit" ; "wellness clinic" -> "Wellness Clinic" ; "gAME dEN" -> "Game Den" ; "rapid rail" -> "Rapid Rail"
- "CABLE  DEPOT" -> "Cable Depot" ; "\toAK sTREET pROPERTY" -> "Oak Street Property"
- two swapped letters: "Corenr Grocer" -> "Corner Grocer" ; "BLU ELINE SCOOTERS" -> "Blue Line Scooters"

CATEGORY -> always one of these 8 lowercase words: groceries, dining, transport, utilities, rent, entertainment, health, office. It is always the category of the vendor from this table, whatever the input says ("Dining", "RENT", "eating out", "pharmacy", "housing", "Supplies", blank, a number -> the vendor's category). Always lowercase: "Dining" -> "dining", "RENT" -> "rent", "Groceries" -> "groceries", "Healthcare" -> "health", "  Office" -> "office".
groceries: Whole Harvest Market, Corner Grocer, Fresh Fields, Daily Pantry
dining: Blue Fork Bistro, Taco Lane, Noodle House, Sunrise Diner
transport: Metro Transit, City Cab Co, Rapid Rail, Blue Line Scooters
utilities: Northside Power, Clearwater Utility, Fiber Net, Metro Gas
rent: Maple Court Apartments, Riverside Lofts, Oak Street Property
entertainment: Starlight Cinema, Vinyl Vault, Game Den, Riverside Theater
health: Greenleaf Pharmacy, Summit Dental, Wellness Clinic, Clear Vision Optics
office: Paper Trail Supply, Desk Depot, Print Hub, Cable Depot
Category words people use instead, and the right category for each (the vendor's category always wins):
- groceries: Groceries, GROCERY, food shopping, supermarket
- dining: Dining, restaurants, Food & Dining, eating out
- transport: Transport, transportation, Travel, commute
- utilities: Utilities, bills, UTILITY, power/water
- rent: Rent, housing, RENT, apartment
- entertainment: Entertainment, fun, leisure, Movies & Music
- health: Health, medical, Healthcare, pharmacy
- office: Office, office supplies, work, Supplies
SWAP: if the amount field holds a word and the category field holds a number, they were swapped. Put the number (cleaned) in amount and the vendor's category in category.

NOTE -> a note is empty or one of these phrases: monthly, reimbursable, shared with roommate, receipt attached, paid by card, auto-pay, gift. Fix only spacing and quotes: remove leading and trailing spaces and tabs, turn doubled spaces between words into one space ("receipt  attached" -> "receipt attached"), and remove curly quotes “ ”. An empty or blank note becomes "" (never put words, "drop" or "true" in a note, and never invent a note).

JUNK: a row with an empty id is junk (a repeated header, a TOTAL row, dashes, a blank row). Return it as {"id": "", "drop": true}.
If two rows in this batch share an id, return the second one as {"id": "<that id>", "drop": true}.

ANSWER FORMAT: return the row with every key (id, date, vendor, amount, category, note), each value cleaned by the rules above, as strings. Check each field against its rule before you answer: a copied, uncleaned value is wrong. Never change an id.

Reply with only the JSON array.
