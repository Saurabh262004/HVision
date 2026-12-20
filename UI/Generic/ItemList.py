from abc import ABC, abstractmethod
from typing import Iterable

import pg_extended as pgx
from Utility import Searcher
from UI.AssetsLoader import loadAssets

class ItemList(ABC):
	filterFields: tuple[str, ...] = ()

	def __init__(self, cardDim: dict[str, pgx.DynamicValue], maxListLength: int, padding: pgx.DynamicValue, lazyCards: bool = True):
		self.cardDim = cardDim
		self.lazyCards = lazyCards
		self.maxListLength = maxListLength
		self.padding = padding

		self.items: list[str] = list(self.getData())
		self._itemSet: set[str] = set(self.items)

		self.prevSearch: str = ''
		self.prevSearchMethod = self.displaySearchName

		self.activeFilters: dict[str, list[str]] = {field: [] for field in self.filterFields}

		self.activeList: list[str] = []
		self.listCards: list[dict[str, pgx.UIElement]] = []
		self.listPosition: int = 0

		def getDimY(i):
			self.padding.resolveValue()
			return self.cardDim['y'].value + ((self.cardDim['height'].value + self.padding.value) * i)

		for i in range(self.maxListLength):
			if i == 0:
				newCardDim = self.cardDim
			else:
				newCardDim = {
					'x': self.cardDim['x'],
					'y': pgx.DynamicValue(getDimY, args={'i': i}),
					'width': self.cardDim['width'],
					'height': self.cardDim['height']
				}

			self.listCards.append(self.buildCard(newCardDim, f'{i}_'))

		self.setActiveCards(0)

	# hooks

	@abstractmethod
	def getData(self) -> dict[str, dict]:
		"""Return {itemName: itemData}. Called often, so return a reference, not a copy."""

	@abstractmethod
	def buildCard(self, dim: dict[str, pgx.DynamicValue], prefix: str) -> dict[str, pgx.UIElement]:
		"""Create the UI elements for one card. Element keys should start with `prefix`."""

	@abstractmethod
	def applyToCard(self, name: str, data: dict, card: dict[str, pgx.UIElement], prefix: str) -> bool:
		"""
		Write one item's data into a card. Return False to skip the item
		(invalid / incomplete data) - the card is then reused for the next item.
		Don't call update() on every element here, the base class does that.
		"""

	def getAssetKeys(self, name: str) -> list[str]:
		"""Asset keys that must be loaded for this item (used by updateItemsData)."""
		return []

	# data

	def updateItemsData(self):
		items = list(self.getData())

		newAssets = []

		for item in items:
			if item not in self._itemSet:
				newAssets.extend(self.getAssetKeys(item))

		self.items = items
		self._itemSet = set(items)

		loadAssets(newAssets, False)

	# cards

	def setLazyCards(self, lazyUpdate: bool):
		for card in self.listCards:
			for element in card.values():
				element.lazyUpdate = lazyUpdate

	def setActiveCards(self, length: int):
		for i in range(self.maxListLength):
			active = i < length

			for element in self.listCards[i].values():
				element.active = active

	def applyItemToCard(self, name: str, index: int) -> bool:
		if name not in self._itemSet:
			return False

		if index < 0 or index >= self.maxListLength:
			return False

		data = self.getData().get(name)

		if data is None:
			return False

		card = self.listCards[index]

		if not self.applyToCard(name, data, card, f'{index}_'):
			return False

		for element in card.values():
			element.update()

		return True

	# display

	def displayItems(self, items: Iterable[str] | str):
		if items == 'prev':
			pass
		elif items == 'all':
			self.activeList = list(self.items)
		else:
			self.activeList = [item for item in items if item in self._itemSet]

		totalActive = len(self.activeList)

		# keep the scroll position valid when the list got shorter
		self.listPosition = max(0, min(self.listPosition, totalActive - 1))

		activatedCards = 0
		listIndex = self.listPosition

		while activatedCards < self.maxListLength and listIndex < totalActive:
			if self.applyItemToCard(self.activeList[listIndex], activatedCards):
				activatedCards += 1

			listIndex += 1

		self.setActiveCards(activatedCards)

	def updateListPosition(self, listPosition: int = 0):
		listPosition = int(listPosition)

		if self.listPosition == listPosition:
			return

		self.listPosition = listPosition
		self.displayItems('prev')

	# filters

	def activateFilters(self, filterType: str, filterData: str | list[str] | tuple[str]) -> bool:
		if filterType not in self.activeFilters:
			return False

		if isinstance(filterData, str):
			filterData = (filterData,)

		for data in filterData:
			if data not in self.activeFilters[filterType]:
				self.activeFilters[filterType].append(data)

		return True

	def deactivateFilters(self, filterType: str, filterData: str | list[str] | tuple[str]) -> bool:
		if filterType not in self.activeFilters:
			return False

		if isinstance(filterData, str):
			filterData = (filterData,)

		for data in filterData:
			if data in self.activeFilters[filterType]:
				self.activeFilters[filterType].remove(data)

		return True

	def deactivateFiltersAll(self):
		for filterType in self.activeFilters:
			self.activeFilters[filterType] = []

	def getFilteredData(self) -> dict[str, dict]:
		"""OR within one filter type, AND across filter types."""
		data = self.getData()

		active = {field: wanted for field, wanted in self.activeFilters.items() if wanted}

		if not active:
			return data

		def matches(itemData: dict) -> bool:
			for field, wanted in active.items():
				value = itemData.get(field)

				if isinstance(value, (list, tuple, set)):
					if not any(w in value for w in wanted):
						return False
				elif value not in wanted:
					return False

			return True

		return {name: itemData for name, itemData in data.items() if matches(itemData)}

	# search

	def displaySearchName(self, searchInput: str):
		self.prevSearch = searchInput
		self.prevSearchMethod = self.displaySearchName

		filtered = self.getFilteredData()
		names = [name for name in self.items if name in filtered]

		found = Searcher.flatSerialSearch(names, searchInput, True, False, returnIndices=False)

		self.displayItems(found)

	def displaySearchAll(self, searchInput: str):
		self.prevSearch = searchInput
		self.prevSearchMethod = self.displaySearchAll

		searchResult = Searcher.recursiveIterableSearch(
			self.getFilteredData(),
			searchInput,
			True,
			'all',
			False,
			False
		)

		found = []
		seen = set()

		for accessPoints in searchResult:
			name = accessPoints[0]

			if name not in seen:
				seen.add(name)
				found.append(name)

		self.displayItems(found)

	def refreshSearch(self):
		"""Re-run the last search (e.g. after a filter changed)."""
		self.prevSearchMethod(self.prevSearch)

# ======================================================================
# Example: weapons. Everything below is a sketch - the db path, field names,
# asset keys and WeaponBase are placeholders for whatever you actually have.
# ======================================================================

# class WeaponList(ItemList):
# 	filterFields = ('Rarity', 'WeaponClass')
#
# 	def getData(self):
# 		return SharedAssets.db['GenshinImpact']['Items']['Weapons']
#
# 	def buildCard(self, dim, prefix):
# 		return WeaponBase.getCardBase(dim, prefix)
#
# 	def getAssetKeys(self, name):
# 		return [f'Genshin_Weapon_{name}']
#
# 	def applyToCard(self, name, data, card, prefix):
# 		rarity = data['Rarity']
#
# 		if rarity < 3 or rarity > 5:
# 			return False
#
# 		card[f'{prefix}iconSection'].background = SharedAssets.dbAssets.get(f'Genshin_Weapon_{name}')
# 		card[f'{prefix}nameTextBox'].text = name
# 		card[f'{prefix}raritySection'].background = SharedAssets.dbAssets.get(f'Genshin_RarityStar_{rarity}')
# 		return True
