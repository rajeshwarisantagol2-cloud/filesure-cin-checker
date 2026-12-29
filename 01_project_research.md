# 01 – Project Research

## Goal
Build a simple web application that accepts multiple Indian CIN and LLPIN identifiers and checks whether each value follows the expected format.

## CIN structure researched
A CIN contains 21 characters. Its components include:
- Listing prefix (`L` or `U`)
- Industry code (five digits)
- State code (two letters)
- Incorporation year (four digits)
- Company type code (three letters)
- Registration number (six digits)

## LLPIN format used
The application checks an LLPIN pattern of three letters followed by four digits, allowing an optional hyphen.

## Important limitation
A format match does not prove that an entity exists or that its details are current. Official MCA record verification is not implemented.
