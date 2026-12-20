from  UI.Generic.ItemList import ItemList
from UI.Cards.Genshin.CharacterBase import CharacterBase 
import SharedAssets

class CharacterList(ItemList):
	filterFields = ('Rarity', 'Element', 'WeaponClass', 'Region', 'Model')

	def getData(self):
		return SharedAssets.db['GenshinImpact']['Items']['Characters']

	def buildCard(self, dim, prefix):
		return CharacterBase.getCardBase(dim, prefix)

	def getAssetKeys(self, name):
		return [f'Genshin_Character_{name}']

	def applyToCard(self, name, data, card, prefix):
		rarity = data['Rarity']
		element = data['Element']
		weaponClass = data['WeaponClass']
		region = data['Region']

		if rarity < 4 or rarity > 5:
			return False

		if 'N/A' in element or 'N/A' in weaponClass:
			return False

		if 'N/A' in region:
			region = 'Unknown'

		assets = SharedAssets.dbAssets
		rarityBack = assets.get(f'Genshin_RarityBack_{rarity}')

		cardSection = card[f'{prefix}cardSection']
		cardSection.defaultBG = rarityBack
		cardSection.section.background = rarityBack
		cardSection.section.update()

		card[f'{prefix}iconSection'].background = assets.get(f'Genshin_Character_{name}')
		card[f'{prefix}nameTextBox'].text = name
		card[f'{prefix}elementSection'].background = assets.get(f'Genshin_Element_{element}')
		card[f'{prefix}weaponTypeSection'].background = assets.get(f'Genshin_Weapon_Class_{weaponClass}')
		card[f'{prefix}nationSection'].background = assets.get(f'Genshin_Region_{region}')
		card[f'{prefix}raritySection'].background = assets.get(f'Genshin_RarityStar_{rarity}')
		card[f'{prefix}raritySection'].backgroundSizePercent = (100 / 6) * rarity

		return True
