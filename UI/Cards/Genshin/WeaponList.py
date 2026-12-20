from  UI.Generic.ItemList import ItemList
from UI.Cards.Genshin.WeaponBase import WeaponBase
import SharedAssets

class WeaponList(ItemList):
	filterFields = ('Rarity', 'BaseATK', '2ndStat', 'Passive', 'WeaponClass')

	def getData(self):
		return SharedAssets.db['GenshinImpact']['Items']['Weapons']

	def buildCard(self, dim, prefix):
		return WeaponBase.getCardBase(dim, prefix)

	def getAssetKeys(self, name):
		return [f'Genshin_Weapon_{name}']

	def applyToCard(self, name, data, card, prefix):
		rarity = data['Rarity']
		weaponClass = data['WeaponClass']

		if rarity > 5:
			return False

		assets = SharedAssets.dbAssets
		rarityBack = assets.get(f'Genshin_RarityBack_{rarity}')

		cardSection = card[f'{prefix}cardSection']
		cardSection.defaultBG = rarityBack
		cardSection.section.background = rarityBack
		cardSection.section.update()

		card[f'{prefix}iconSection'].background = assets.get(f'Genshin_Weapon_{name}')
		card[f'{prefix}nameTextBox'].text = name
		card[f'{prefix}weaponTypeSection'].background = assets.get(f'Genshin_Weapon_Class_{weaponClass}')
		card[f'{prefix}raritySection'].background = assets.get(f'Genshin_RarityStar_{rarity}')

		if rarity > 1:
			card[f'{prefix}raritySection'].backgroundSizePercent = (100 / 6) * rarity

		else:
			card[f'{prefix}raritySection'].backgroundSizePercent = (100 / 3)

		return True

