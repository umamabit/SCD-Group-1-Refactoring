# STEP 1 ONLY - Member 5, Aqsa Asif - Refactoring 1 (constants)
# This is the ORIGINAL long update_quality() method, with only the
# magic numbers replaced by named constants. No method was extracted
# yet - that is Step 2 (see gilded_rose.py in this same folder).
# Commit this first as:  refactor: replace magic numbers with constants
# Then commit gilded_rose.py as:
#   refactor: extract Aged Brie and Backstage methods
#
# The 24 characterization tests must pass on this file too.
# To test it, copy it over gilded_rose.py and run:
#   python -m pytest test_characterization.py -v

MAX_QUALITY = 50
MIN_QUALITY = 0
SULFURAS_QUALITY = 80
BACKSTAGE_DOUBLE_SELL_IN = 11
BACKSTAGE_TRIPLE_SELL_IN = 6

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


class GildedRose(object):
    def __init__(self, items):
        self.items = items

    def update_quality(self):
        for item in self.items:
            if item.name != AGED_BRIE and item.name != BACKSTAGE_PASSES:
                if item.quality > MIN_QUALITY:
                    if item.name != SULFURAS:
                        item.quality = item.quality - 1
            else:
                if item.quality < MAX_QUALITY:
                    item.quality = item.quality + 1
                    if item.name == BACKSTAGE_PASSES:
                        if item.sell_in < BACKSTAGE_DOUBLE_SELL_IN:
                            if item.quality < MAX_QUALITY:
                                item.quality = item.quality + 1
                        if item.sell_in < BACKSTAGE_TRIPLE_SELL_IN:
                            if item.quality < MAX_QUALITY:
                                item.quality = item.quality + 1
            if item.name != SULFURAS:
                item.sell_in = item.sell_in - 1
            if item.sell_in < 0:
                if item.name != AGED_BRIE:
                    if item.name != BACKSTAGE_PASSES:
                        if item.quality > MIN_QUALITY:
                            if item.name != SULFURAS:
                                item.quality = item.quality - 1
                    else:
                        item.quality = item.quality - item.quality
                else:
                    if item.quality < MAX_QUALITY:
                        item.quality = item.quality + 1
