Every row you receive has an empty id. It is junk: a repeated header, a TOTAL line, a row of dashes, or a blank row. It is not a transaction.

For every row, answer {"id": "", "drop": true}. One object per row, in order.

Reply with only the JSON array.
