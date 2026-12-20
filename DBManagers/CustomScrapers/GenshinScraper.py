import time
from bs4 import BeautifulSoup
from DBManagers.CustomScrapers.Helpers import getFandomPageHTML, getImage, parsePassive, getTitleIconPair, safeAttr

def getCharacterData(tr: BeautifulSoup) -> list[str, dict]:
	data = {}

	rowData = tr.find_all('td')

	name = rowData[0].find('a').get('title')

	data['Icon'] = getImage(rowData[0].find('img'))
	data['Rarity'] = safeAttr(lambda: int(rowData[2].find('img').get('alt')[0]), 'N/A')
	data['Model'] = safeAttr(lambda: rowData[6].find('a').get_text(), 'N/A')
	data['ReleaseDate'] = safeAttr(lambda: rowData[7].get('data-release'), 'N/A')
	data['ReleaseVersion'] = safeAttr(lambda: rowData[8].get('data-version'), 'N/A')

	data['Element'], data['ElementIcon'] = getTitleIconPair(rowData[3])
	data['WeaponClass'], data['WeaponClassIcon'] = getTitleIconPair(rowData[4])
	data['Region'], data['RegionIcon'] = getTitleIconPair(rowData[5])

	return name, data

def getWeaponData(tr: BeautifulSoup) -> list[str, dict]:
	data = {}

	rowData = tr.find_all('td')

	name = rowData[0].find('a').get('title')

	data['Icon'] = getImage(rowData[0].find('img'))
	data['Rarity'] = safeAttr(lambda: int(rowData[2].find('img').get('alt')[0]))

	def parseBaseATK(value: str) -> tuple[int, int] | None:
		if value == "None":
			return None

		max, min = value.strip(")").split("(")

		return {
			'min': int(min),
			'max': int(max)
		}

	data['BaseATK'] = parseBaseATK(safeAttr(lambda: rowData[3].get_text().strip()))

	def parse2ndStat(value: str) -> dict | None:
		if value == "None":
			return None

		stat, values = value.rsplit(" ", 1)

		max, min = values.rstrip(")").split("(")
		isPercent = False

		if min.endswith('%'):
			isPercent = True
			min = float(min[:-1])
			max = float(max[:-1])
		else:
			min = int(min)
			max = int(max)

		return {
			'stat': stat,
			'min': min,
			'max': max,
			'isPercent': isPercent
		}

	data['2ndStat'] = parse2ndStat(safeAttr(lambda: rowData[4].get_text().strip()))

	data['Passive'] = parsePassive(rowData[5])

	return name, data

def getData() -> list[dict, int, int, int]:
	fetchStart = time.time()
	characterHTML = getFandomPageHTML('genshin-impact', 'Character/List')
	time.sleep(2)
	weaponHTML = getFandomPageHTML('genshin-impact', 'Weapon/List/By_Weapon_Type')
	fetchTime = int((time.time() - fetchStart) * 1000) - 2000

	processStart = time.time()

	characterRows = BeautifulSoup(characterHTML, 'html.parser').find('tbody').find_all('tr')[1:]
	characters = {}
	for row in characterRows:
		name, cData = getCharacterData(row)
		characters[name] = cData

	weaponTables = BeautifulSoup(weaponHTML, 'html.parser').find_all('tbody')
	WEAPON_CLASSES = ('Sword', 'Claymore', 'Polearm', 'Catalyst', 'Bow')
	weapons = {}
	for i in range(5):
		weaponRows = weaponTables[i].find_all('tr')[1:]

		for row in weaponRows:
			name, wData = getWeaponData(row)
			wData['WeaponClass'] = WEAPON_CLASSES[i]
			weapons[name] = wData

	processTime = int((time.time() - processStart) * 1000)

	data = {
		'Items': {
			'Characters': characters,
			'Weapons': weapons
		}
	}

	return data, fetchTime, processTime, 2000
