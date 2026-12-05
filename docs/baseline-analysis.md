# Baseline Analysis — Gilded Rose (Group 1)

## 1. System Overview
Gilded Rose is a small shop system in Python. Every day, `update_quality()`
in `gilded_rose.py` updates each item's `sell_in` and `quality`.

Rules from `GildedRoseRequirements.txt`:
- Normal item: quality -1 per day, -2 per day after the sell-by date.
- Aged Brie: quality +1 per day, +2 per day after the sell-by date.
- Backstage passes: quality +1, +2 when sell_in is 10 or less,
  +3 when sell_in is 5 or less, and 0 after the concert.
- Sulfuras: quality never changes, sell_in never changes. Quality is 80.
- Quality is never below 0 and never above 50, except Sulfuras (80).

Current code: 61 lines in `gilded_rose.py`.
- 1 class: `GildedRose`
- 1 long method: `update_quality()`, lines 9-49
- 1 data class: `Item` (name, sell_in, quality) — do not change this class.
- Existing test: `test_gilded_rose.py` has only 1 placeholder test, `test_foo`,
  which is supposed to fail. It does not test the real rules.

## 2. Code Smells Found

| No. | Code Smell | Where in code | Why it is bad | Fowler Technique | Fixed by |
| --- | --- | --- | --- | --- | --- |
| 1 | Long Method | `update_quality()`, lines 9-49, about 40 lines | One function does everything: Aged Brie, Backstage, Sulfuras, normal items, sell_in and quality. Changing one item can break another. | Extract Method | Member 5 |
| 2 | Magic Numbers | `50`, `11`, `6`, `0`, `1` in many lines, e.g. `if item.quality < 50` | Numbers have no name. 50 means maximum quality, 11 and 6 mean Backstage limits, but the code never says that. Changing a limit means finding every number by hand. | Replace Magic Number with Symbolic Constant | Member 5 |
| 3 | Nested Conditionals | Lines 35-43, 5 levels deep: `if sell_in < 0`, `if name != "Aged Brie"`, `if name != "Backstage..."`, `if quality > 0`, `if name != "Sulfuras"` | Hard to read and easy to break. One wrong level changes the wrong item. | Decompose Conditional / Replace Nested Conditional with Guard Clauses | Member 6 |
| 4 | Duplicated Code | `if item.quality < 50` written 5 times, `if item.name != "Sulfuras, Hand of Ragnaros"` written 4 times, `if item.quality > 0` written 2 times | The same rule is in many places. Fixing it in one place leaves the other places wrong. | Extract Method | Member 5 |
| 5 | Type Code | `if item.name == "Aged Brie"`, `if item.name == "Backstage passes to a TAFKAL80ETC concert"`, `if item.name != "Sulfuras, Hand of Ragnaros"` | The code decides what to do by reading the name string. Adding a new item type means adding a new `if` in many places. | Replace Conditional with Polymorphism | Member 6 |

## 3. Target Design (After Refactoring)
- Before: 1 class `GildedRose`, 1 long method, 61 lines.
- After: 1 base class + 4 small item classes, one for each item type:
  Normal, Aged Brie, Backstage, Sulfuras.
- Each small class has its own short `update()` method with only its own rule.
- Constants: `MAX_QUALITY = 50`, `MIN_QUALITY = 0`,
  `SULFURAS_QUALITY = 80`, Backstage limits 10 and 5.
- Behaviour must stay exactly the same. Characterization tests
  (Member 4) must pass before and after every refactoring.

## 4. What Member 2 Does NOT Do
- Does not change `gilded_rose.py` — that is Members 5 and 6.
- Does not write tests — that is Member 4.
- Does not draw the UML — that is Member 3.
