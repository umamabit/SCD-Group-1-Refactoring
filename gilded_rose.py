# Gilded Rose - Member 5, Aqsa Asif (Refactoring Dev 1)
# Issue #4 - Refactoring 1 and 2
#
# Refactoring 1: Replace Magic Number with Symbolic Constant.
#   The numbers 50, 0, 11 and 6 now have names, so a reader knows
#   what each number means without guessing.
# Refactoring 2: Extract Method.
#   Aged Brie and Backstage passes are taken out of the long
#   update_quality() method into their own small methods.
#   Normal items get their own small method too, so update_quality()
#   only decides WHICH method to call.
#
# Nothing about the behaviour changed. Only the structure changed.
# The 24 characterization tests in test_characterization.py must
# still pass after this change.
#
# How to run the tests:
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
        # One line per item type. No rules live here any more.
        for item in self.items:
            if item.name == AGED_BRIE:
                self.update_aged_brie(item)
            elif item.name == BACKSTAGE_PASSES:
                self.update_backstage_pass(item)
            elif item.name == SULFURAS:
                # Sulfuras never changes, so do nothing.
                pass
            else:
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
