# STEP 3 ONLY - Member 6, Fatima Akbar - Refactoring 3 (guard clauses)
# This is Aqsa's code (Refactoring 1 and 2) with only one change:
# the dispatch in update_quality() now uses guard clauses.
# Sulfuras and each special item return early, so there is no
# nested if / elif chain and no empty "pass" branch any more.
# Commit this first as:
#   refactor: use guard clauses in update_quality
# Then commit gilded_rose.py as:
#   refactor: replace conditional with polymorphism
#
# The 30 characterization tests must pass on this file too.
# To test it, copy it over gilded_rose.py and run:
#   python -m pytest test_characterization.py -v

# The highest quality any item can have, except Sulfuras.
MAX_QUALITY = 50
# The lowest quality any item can have.
MIN_QUALITY = 0
# Sulfuras quality is always 80. The code never changes it,
# so this number is written here so the next person knows it.
SULFURAS_QUALITY = 80
# Backstage passes gain extra quality when sell_in is below 11.
BACKSTAGE_DOUBLE_SELL_IN = 11
# Backstage passes gain even more quality when sell_in is below 6.
BACKSTAGE_TRIPLE_SELL_IN = 6

# Item names, written once here instead of repeated in many places.
AGED_BRIE = "Aged Brie"
BACKSTAGE_PASSES = "Backstage passes to a TAFKAL80ETC concert"
SULFURAS = "Sulfuras, Hand of Ragnaros"


class Item:
    def __init__(self, name, sell_in, quality):
        self.name = name
        self.sell_in = sell_in
        self.quality = quality

    def __repr__(self):
        return "%s, %s, %s" % (self.name, self.sell_in, self.quality)


class GildedRose:
    def __init__(self, items):
        self.items = items

    def update_quality(self):
        for item in self.items:
            self.update_one(item)

    def update_one(self, item):
        # Guard clause: Sulfuras never changes, so stop here.
        if item.name == SULFURAS:
            return
        # Guard clause: Aged Brie has its own rule, so stop here.
        if item.name == AGED_BRIE:
            self.update_aged_brie(item)
            return
        # Guard clause: Backstage passes have their own rule.
        if item.name == BACKSTAGE_PASSES:
            self.update_backstage_pass(item)
            return
        # Anything else is a normal item.
        self.update_normal_item(item)

    def increase_quality(self, item):
        # Quality goes up by 1, but never above 50.
        if item.quality < MAX_QUALITY:
            item.quality = item.quality + 1

    def decrease_quality(self, item):
        # Quality goes down by 1, but never below 0.
        if item.quality > MIN_QUALITY:
            item.quality = item.quality - 1

    def update_normal_item(self, item):
        # Normal item: quality -1 per day, -2 after the sell-by date.
        self.decrease_quality(item)
        item.sell_in = item.sell_in - 1
        if item.sell_in < 0:
            self.decrease_quality(item)

    def update_aged_brie(self, item):
        # Aged Brie: quality +1 per day, +2 after the sell-by date.
        self.increase_quality(item)
        item.sell_in = item.sell_in - 1
        if item.sell_in < 0:
            self.increase_quality(item)

    def update_backstage_pass(self, item):
        # Backstage pass: quality +1, +2 when 10 days or less are left,
        # +3 when 5 days or less are left, and 0 after the concert.
        self.increase_quality(item)
        if item.sell_in < BACKSTAGE_DOUBLE_SELL_IN:
            self.increase_quality(item)
        if item.sell_in < BACKSTAGE_TRIPLE_SELL_IN:
            self.increase_quality(item)
        item.sell_in = item.sell_in - 1
        if item.sell_in < 0:
            item.quality = MIN_QUALITY
