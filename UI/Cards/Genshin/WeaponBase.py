import pygame as pg
import pg_extended as pgx
from SharedAssets import FONTS

type NumValue = pgx.DynamicValue | pgx.AnimatedValue | int | float

class WeaponBase:
	@staticmethod
	def getCardBase(cardDim: dict[str, NumValue], prefix: str = '') -> dict[str, pgx.UIElement]:
		cardBase = {}

		cardButton = pgx.Button(
			pgx.TextBox(
				pgx.Section(
					cardDim,
					pg.Color(255, 255, 255, 64),
					7,
					'squish',
					'center_right'
				), '', 'Arial', pg.Color(236, 228, 217)
			)
		)

		iconSection = pgx.Section(
			{
				'x': pgx.DynamicValue(lambda: cardDim['x'].value + (cardDim['width'].value / 100)),
				'y': cardDim['y'],
				'width': cardDim['height'],
				'height': cardDim['height']
			}, pg.Color(255, 255, 255, 64)
		)

		nameSection = pgx.Section(
			{
				'x': pgx.DynamicValue(lambda: iconSection.x + (iconSection.width * 1.1)),
				'y': cardDim['y'],
				'width': pgx.DynamicValue(lambda: cardButton.section.width - iconSection.width),
				'height': cardDim['height']
			}, pg.Color(255, 255, 255, 64)
		)

		nameTextBox = pgx.TextBox(
			nameSection,
			'characterName',
			FONTS['ibmplexmono-regular'],
			pg.Color(236, 228, 217),
			pgx.DynamicValue(lambda: nameSection.height * .34)
		)

		nameTextBox.alignTextHorizontal = 'left'
		nameTextBox.paddingLeft = 2

		nameTextBox.update()

		raritySection = pgx.Section(
			{
				'x': pgx.DynamicValue(lambda: cardButton.section.x + (cardButton.section.width - (cardButton.section.height * 3))),
				'y': cardDim['y'],
				'width': pgx.DynamicValue(lambda: cardButton.section.height * 2),
				'height': cardDim['height']
			}, pg.Color(255, 255, 255, 64), backgroundPosition='center_right'
		)

		weaponTypeSection = pgx.Section(
			{
				'x': pgx.DynamicValue(lambda: cardButton.section.x + (cardButton.section.width - (cardButton.section.height))),
				'y': cardDim['y'],
				'width': cardDim['height'],
				'height': cardDim['height']
			}, pg.Color(255, 255, 255, 64), backgroundSizePercent=65
		)

		cardBase[f'{prefix}cardSection'] = cardButton
		cardBase[f'{prefix}iconSection'] = iconSection
		cardBase[f'{prefix}nameTextBox'] = nameTextBox
		cardBase[f'{prefix}weaponTypeSection'] = weaponTypeSection
		cardBase[f'{prefix}raritySection'] = raritySection

		return cardBase
