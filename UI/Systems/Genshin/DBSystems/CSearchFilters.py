import pygame as pg
import pg_extended as pgx
import SharedAssets
from UI.Cards.Genshin.CharacterList import CharacterList

def getSystem() -> pgx.System:
	window: pgx.Window = SharedAssets.app

	if 'GCDBFilters' in window.systems:
		return False

	system = pgx.System(preLoadState=True)

	filtersHeader = pgx.TextBox(
		pgx.Section(
			{
				'x': pgx.DynamicValue(SharedAssets.app, 'screenWidth', percent=68),
				'y': pgx.DynamicValue(window, 'screenHeight', percent=7),
				'width': pgx.DynamicValue(SharedAssets.app, 'screenWidth', percent=29),
				'height': pgx.DynamicValue(window, 'screenHeight', percent=4)
			}, pg.Color(250, 250, 250, 64), 7
		), 'Filters', SharedAssets.FONTS['ibmplexmono-regular'], pg.Color(200, 200, 200)
	)

	filtersHeader.drawSectionDefault = True

	filterSection = pgx.Section(
		{
			'x': pgx.DynamicValue(SharedAssets.app, 'screenWidth', percent=68),
			'y': pgx.DynamicValue(window, 'screenHeight', percent=14),
			'width': pgx.DynamicValue(SharedAssets.app, 'screenWidth', percent=29),
			'height': pgx.DynamicValue(window, 'screenHeight', percent=83)
		}, pg.Color(250, 250, 250, 64), 7
	)

	filterList = pgx.List(
		{
			'x': pgx.DynamicValue(lambda: filterSection.x + (filterSection.width / 20)),
			'y': pgx.DynamicValue(lambda: filterSection.y + (filterSection.height / 40))
		},
		pgx.Section(
			{
				'x': pgx.DynamicValue(lambda: filterSection.x + (filterSection.width / 20)),
				'y': pgx.DynamicValue(lambda: filterSection.y + (filterSection.height / 40)),
				'width': pgx.DynamicValue(filterSection, 'width', percent=90),
				'height': pgx.DynamicValue(filterSection, 'height', percent=20)
			}, pg.Color(255, 255, 255, 128)
		), 4,
		pgx.DynamicValue(filterSection, 'height', percent=3)
	)

	filterList.elements[0].dimensions['height'] = pgx.DynamicValue(filterSection, 'height', percent=10)

	rarityHeader = pgx.TextBox(
		filterList.elements[0],
		'Rarity:',
		SharedAssets.FONTS['ibmplexmono-medium'],
		pg.Color(250, 250, 250),
		pgx.DynamicValue(filterList.elements[0], 'height', percent=30)
	)

	rarityHeader.alignTextHorizontal = 'left'
	rarityHeader.alignTextVertical = 'center'
	#rarityHeader.drawSectionDefault = True

	def rarityFilter(rarity: str):
		window.customData['GCList'].toggleFilter('Rarity', rarity)
		window.customData['GCList'].refreshSearch()

	rarity4 = pgx.Button(
		pgx.TextBox(
			pgx.Section(
				{
					'x': pgx.DynamicValue(lambda: filterList.elements[0].x + filterList.elements[0].width * .3),
					'y': pgx.DynamicValue(lambda: filterList.elements[0].y + (filterList.elements[0].height * .15)),
					'width': pgx.DynamicValue(filterList.elements[0], 'width', percent=15),
					'height': pgx.DynamicValue(filterList.elements[0], 'height', percent=70)
				}, SharedAssets.dbAssets['Genshin_RarityStar_1'], backgroundSizePercent=50, backgroundPosition='center-right', borderRadius=5
			), '4', SharedAssets.FONTS['ibmplexmono-regular'], pg.Color(236, 228, 217), pgx.DynamicValue(filterList.elements[0], 'height', percent=30)
		), callback=pgx.CallbackSet((
			pgx.Callback(('mouseDown',), lambda: rarityFilter(4)),
		)), border=2, pressedBorderBG=pg.Color(85, 127, 163)
	)
	rarity4.textBox.alignTextHorizontal = 'left'
	rarity4.textBox.paddingLeft = 1
	rarity4.section.backgroundOffset = (-5, 0)

	rarity5 = pgx.Button(
		pgx.TextBox(
			pgx.Section(
				{
					'x': pgx.DynamicValue(lambda: filterList.elements[0].x + filterList.elements[0].width * .5),
					'y': pgx.DynamicValue(lambda: filterList.elements[0].y + (filterList.elements[0].height * .15)),
					'width': pgx.DynamicValue(filterList.elements[0], 'width', percent=15),
					'height': pgx.DynamicValue(filterList.elements[0], 'height', percent=70)
				}, SharedAssets.dbAssets['Genshin_RarityStar_1'], backgroundSizePercent=50, backgroundPosition='center-right', borderRadius=5
			), '5', SharedAssets.FONTS['ibmplexmono-regular'], pg.Color(236, 228, 217), pgx.DynamicValue(filterList.elements[0], 'height', percent=30)
		), callback=pgx.CallbackSet((
			pgx.Callback(('mouseDown',), lambda: rarityFilter(5)),
		)), border=2, pressedBorderBG=pg.Color(85, 127, 163)
	)
	rarity5.textBox.alignTextHorizontal = 'left'
	rarity5.textBox.paddingLeft = 1
	rarity5.section.backgroundOffset = (-5, 0)

	system.addElements({
		'filtersHeader': filtersHeader,
		'filterSection': filterSection,
		'rarityHeader': rarityHeader,
		'rarity4Button': rarity4,
		'rarity5Button': rarity5,
		'elementsSection': filterList.elements[1],
		'weaponsSection': filterList.elements[2],
		'regionSection': filterList.elements[3],
	})

	return system
