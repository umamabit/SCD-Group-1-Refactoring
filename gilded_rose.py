# Gilded Rose - Member 6, Fatima Akbar (Refactoring Dev 2)
# Issue #5 - Refactoring 3 and 4
#
# Refactoring 3: Guard Clauses / Decompose Conditional.
#   The old update_quality() chose the rule with a nested
#   if / elif chain. Now each special case is handled first
#   and the choice is made in one place, in GildedRose.
#
# Refactoring 4: Replace Conditional with Polymorphism.
#   Each item type now has its own small class, and each class
#   knows its own rule in its own update(item) method:
#     NormalItem, AgedBrie, BackstagePass, Sulfuras.
#   They all inherit from ItemUpdater, so GildedRose only has
#   to ask the right updater to update the item. There is no
#   if / elif chain left in update_quality() at all.
#   This matches the "after" UML diagram (docs/design-model.png).
#
# Nothing about the behaviour changed. Only the structure changed.
# The 30 characterization tests in test_characterization.py must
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


class ItemUpdater:
    # Base class for all item updaters. Each subclass has its
    # own update() method with its own rule. The base update()
    # does nothing, so a subclass that forgets its rule would
    # leave the item unchanged instead of crashing.

    def update(self, item):
        pass

    def increase_quality(self, item):
        # Quality goes up by 1, but never above 50.
        if item.quality < MAX_QUALITY:
            item.quality = item.quality + 1

    def decrease_quality(self, item):
        # Quality goes down by 1, but never below 0.
        if item.quality > MIN_QUALITY:
            item.quality = item.quality - 1


class NormalItem(ItemUpdater):
    def update(self, item):
        # Normal item: quality -1 per day, -2 after the sell-by date.
        self.decrease_quality(item)
        item.sell_in = item.sell_in - 1
        if item.sell_in < 0:
            self.decrease_quality(item)


class AgedBrie(ItemUpdater):
    def update(self, item):
        # Aged Brie: quality +1 per day, +2 after the sell-by date.
        self.increase_quality(item)
        item.sell_in = item.sell_in - 1
        if item.sell_in < 0:
            self.increase_quality(item)


class BackstagePass(ItemUpdater):
    def update(self, item):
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


class Sulfuras(ItemUpdater):
    def update(self, item):
        # Sulfuras never changes, so do nothing.
        pass


class GildedRose:
    def __init__(self, items):
        self.items = items
        # One updater for each special item name. Anything that
        # is not listed here is a normal item.
        self.updaters = {
            AGED_BRIE: AgedBrie(),
            BACKSTAGE_PASSES: BackstagePass(),
            SULFURAS: Sulfuras(),
        }
        self.normal_updater = NormalItem()

    def update_quality(self):
        # No if / elif chain here any more. Each item is handed
        # to its own updater, and the updater knows the rule.
        for item in self.items:
            updater = self.updaters.get(item.name, self.normal_updater)
            updater.update(item)
