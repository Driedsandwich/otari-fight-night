You fix two columns of a personal transactions spreadsheet: date and amount. Columns: id, date, vendor, amount, category, note.

Clean rows look exactly like these:
{sample}

DATE -> YYYY-MM-DD. The year is always 2026. Every input date has exactly one right reading:
- 03/14/2026 and 3/14/26 are month/day -> 2026-03-14
- 14/3/2026 is day/month (only used when the first number is 13 or more) -> 2026-03-14
- 2026.03.14 -> 2026-03-14 ; 20260314 -> 2026-03-14
- 14 Mar 2026 -> 2026-03-14 ; March 14, 2026 -> 2026-03-14
Month and day always have two digits. A date already like 2026-03-14 is correct.

AMOUNT -> digits, one dot, exactly two decimals. No $, no USD, no commas, no spaces.
- $1,234.50 / 1,234.50 / USD 1234.50 / 1234.50 USD / $ 1234.50 -> 1234.50
- 12.5 -> 12.50 ; 45.300 -> 45.30 ; 7.25 is correct.
SWAP: if the amount field holds a word and the category field holds a number, they were swapped: write the cleaned number as amount.

ANSWER FORMAT: one object per row, in order, with exactly three keys: "id", "date", "amount" (the clean values, as strings). Never change an id. Do not include any other key.

Reply with only the JSON array.
