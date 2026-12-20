import pygame as pg
import pg_extended as pgx
from UI.Cards.Genshin.WeaponList import WeaponList
import SharedAssets

def getSystem() -> pgx.System:
	window: pgx.Window = SharedAssets.app

	if 'GWDBList' in window.systems:
		return False

	system = pgx.System(preLoadState=True)

	bg = pgx.Section(
		{
			'x': 0,
			'y': 0,
			'width': pgx.DynamicValue(window, 'screenWidth'),
			'height': pgx.DynamicValue(window, 'screenHeight')
		}, pg.Color(20, 10, 20)
	)

	wList = WeaponList(
		{
			'x': pgx.DynamicValue(window, 'screenWidth', percent=10),
			'y': pgx.DynamicValue(window, 'screenHeight', percent=14),
			'width': pgx.DynamicValue(window, 'screenWidth', percent=55),
			'height': pgx.DynamicValue(window, 'screenHeight', percent=7)
		}, 11, pgx.DynamicValue(window, 'screenHeight', percent=1)
	)

	listScroller = None

	def updateWListAfterSearch(value: str):
		nonlocal listScroller, wList

		wList.updateListPosition(0)

		listScroller.value = 0

		wList.displaySearchAll(value)

		listScroller.valueRange = (0, len(wList.activeList) - 1)

	weaponInput = pgx.TextInput(
		pgx.Section(
			{
				'x': pgx.DynamicValue(window, 'screenWidth', percent=10),
				'y': pgx.DynamicValue(window, 'screenHeight', percent=7),
				'width': pgx.DynamicValue(window, 'screenWidth', percent=55),
				'height': pgx.DynamicValue(window, 'screenHeight', percent=4)
			}, pg.Color(250, 250, 250, 64), 7
		), SharedAssets.FONTS['ibmplexmono-regular'], pg.Color(250, 250, 250),
		pgx.Callback(
			('None',),
			updateWListAfterSearch,
			extraArgKeys={'value': 'value'}
		)
	)

	weaponInput.placeholder = 'Search...'
	weaponInput.placeholderTextColor = pg.Color(128, 128, 128)
	weaponInput.setTextBoxValue()

	listScroller = pgx.Slider(
		'vertical',
		pgx.Section(
			{
				'x': pgx.DynamicValue(window, 'screenWidth', percent=99),
				'y': pgx.DynamicValue(window, 'screenHeight', percent=5),
				'width': pgx.DynamicValue(window, 'screenWidth', percent=1),
				'height': pgx.DynamicValue(window, 'screenHeight', percent=95)
			}, pg.Color(0, 0, 0, 0)
		),
		pgx.Section(
			{
				'x': 0,
				'y': 0,
				'width': pgx.DynamicValue(window, 'screenWidth', percent=1),
				'height': pgx.DynamicValue(window, 'screenHeight', percent=4)
			}, pg.Color(255, 255, 255, 128)
		), (0, len(wList.getData()) - 1), -2, pg.Color(255, 255, 255, 0),
		pgx.CallbackSet((
			pgx.Callback(
				('scroll', 'mouseDrag', 'mouseDown', 'mouseUp'),
				wList.updateListPosition,
				extraArgKeys={'value': 'listPosition'}
			),
		)), False
	)

	listScroller.lazyUpdate = False

	system.addElements({
		'bg': bg,
		'weaponInput': weaponInput,
		'listScroller': listScroller
	})

	for card in wList.listCards:
		system.addElements(card)

	window.customData['GWList'] = wList

	wList.displaySearchAll('')

	return system
