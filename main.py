"""Variant 6: one Excel 365 formula turning messy signups into a BCC list.

FILTER keeps rows containing "@", TRIM and LOWER normalise each address,
UNIQUE drops case and spacing twins, and TEXTJOIN stacks the survivors
into one comma separated cell ready to paste. IFERROR covers the
no matches case so the cell explains itself instead of showing #CALC!.
"""

ENTRY = """2,000 signups to one clean BCC list (Excel 365)
Paste in C2; signups in A2:A2000:
=IFERROR(TEXTJOIN(", ",TRUE,UNIQUE(LOWER(TRIM(FILTER(A2:A2000,ISNUMBER(SEARCH("@",A2:A2000))))))),"No valid emails")

Example A -> C2:
Ana@Mail.com
 ana@mail.com
(not an email)
Ben@Mail.com
(blank)
C2: ana@mail.com, ben@mail.com
Case and space twins merge, junk and blanks drop, first seen order kept.
"""

ENTRY += """
When: webinar or newsletter exports before a send. It replaces an hour of sorting 2,000 rows, eyeballing near duplicates, deleting junk, and typing commas between addresses; new signups update C2 by themselves.

Error checklist:
- #NAME? means no Excel 365: older Excel lacks TEXTJOIN, UNIQUE and FILTER.
- Result cut off: one cell caps at 32,767 characters, so split the A range in halves.
- Still duplicated: plus tags like ana+news@ count as different addresses.
- Semicolon locales: swap the formula commas for ; but keep ", " as is.
- It cleans, it does not verify: check consent and bounces before mailing.
"""


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
