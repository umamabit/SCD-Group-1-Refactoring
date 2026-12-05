

# SCD-Group-1-Refactoring

## Project Description
Group 1 refactoring assignment for Software Construction and Development (SWEN-3113).

We refactor the legacy Gilded Rose code in Python to improve its internal design
while preserving its external behaviour. No behaviour is changed, only the code
structure is cleaned up.

Original code: https://github.com/LuRsT/gilded_rose_kata
Forked from: LuRsT/gilded_rose_kata

Repository: https://github.com/umamabit/SCD-Group-1-Refactoring

## What the code does
Gilded Rose is a shop. Every day, `update_quality()` updates each item:

- Normal item: quality -1 per day, -2 per day after the sell-by date.
- Aged Brie: quality +1 per day, +2 per day after the sell-by date.
- Backstage passes: quality +1, +2 when sell_in is 10 or less,
  +3 when sell_in is 5 or less, and 0 after the concert.
- Sulfuras: quality never changes, sell_in never changes. Quality is 80.
- Quality is never below 0 and never above 50, except Sulfuras (80).

## How to run
Prerequisite: install `uv` and Python 3.

Run unit tests:

```
make
```

Run the golden test:

```
make gold
```

## Branches
- `master` - protected, main branch. Only Pull Requests can merge into it.
- `develop` - main working branch. All feature branches merge here first.
- `refactor/*` - one feature branch for each refactoring.

## Group Members
| No. | Name | Roll No. | GitHub Username | Role |
| --- | --- | --- | --- | --- |
| 1 | [Umamatariq] | [SWEN241102062] | Umamabit | Project Lead |
| 2 | [SherazAhmed] | [SWEN241102036] | [sheraz8091] | Analyst |
| 3 | [AnzaAmjad] | [SWEN241102044] | [anzaamjad] | UML Designer |
| 4 | [AbdulRehman] | [SWEN241102054] | [MANII-54] | Testing Lead |
| 5 | [AqsaAsif] | [SWEN241102026] | [aqsaasif] | Refactoring Dev 1 |
| 6 | [FatimaAkbar] | [SWEN241102057] | [fatim-akbar] | Refactoring Dev 2 |
| 7 | [Huzaifa] | [SWEN241102027] | [Zaify605] | SCM & Release Manager |
| 8 | [AbuHuraira] | [SWEN241102035] | [justhuraira] | Report Lead |

## Changelog
### v1.0.0 - [5 DEC]
- Initial release after refactoring. See GitHub Release for details.
