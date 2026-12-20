import os
import time
import SharedAssets
import pygame as pg
from tqdm import tqdm
import pg_extended as pgx
from typing import Iterable
from Utility import Sanitizer

RARITY_COLORS = (
	(121, 124, 128),
	( 87, 142, 118),
	( 85, 127, 163),
	(135, 103, 172),
	(180, 114,  41)
)

def getIcon(path: str) -> pg.Surface | pg.Color:
	try:
		icon = pg.image.load(path).convert_alpha()
	except Exception as e:
		print(f'Failed to load image from "{path}":\n- {e}')
		icon = pg.Surface((64, 64), pg.SRCALPHA)
		icon.fill((255, 0, 64, 128))

	return icon

def getCustomAssets() -> dict[str, pg.Surface]:
	imageDBLocation = SharedAssets.config['ImageDBLocation']

	customAssets = {}

	customAssets['Genshin_RarityStar_1'] = getIcon(
		os.path.join(
			imageDBLocation,
			'Genshin_RarityStar'
		)
	)

	customAssets['Genshin_Region_Unknown'] = getIcon(
		os.path.join(
			imageDBLocation,
			'Genshin_Region_Unknown'
		)
	)

	star = customAssets['Genshin_RarityStar_1']
	starWidth, starHeight = star.get_size()

	for rarity in range(2, 6):
		surface = pg.Surface(
			(rarity * starWidth, starHeight),
			pg.SRCALPHA
		)

		for i in range(rarity):
			surface.blit(star, (i * starWidth, 0))

		customAssets[f'Genshin_RarityStar_{rarity}'] = surface

	for i in range(len(RARITY_COLORS)):
		customAssets[f'Genshin_RarityBack_{i+1}'] = pgx.ImgManipulation.getGradient(
			[RARITY_COLORS[i], (50, 50, 50)],
			[1, 5],
			'right'
		)

	return customAssets

def loadAssets(assetNames: Iterable[str] = None, loadCustoms: bool = True):
	startTime = time.time()

	print('loading assets...')

	totalCustomAssets = 0

	if assetNames is None:
		assetNames = SharedAssets.db['ImageCollectorManifest']

	if isinstance(assetNames, dict):
		assetNames = assetNames.keys()
	elif isinstance(assetNames, tuple):
		assetNames = list(assetNames)

	if loadCustoms:
		customAssets = getCustomAssets()

		totalCustomAssets += len(customAssets)

		SharedAssets.dbAssets.update(customAssets)

	totalAssets = len(assetNames) + totalCustomAssets

	with tqdm(total=len(assetNames), desc='Loading', unit='files') as progBar:

		imageDBLocation = SharedAssets.config['ImageDBLocation']

		for assetName in assetNames:
			OSProofName = Sanitizer.OSProofName(assetName)

			SharedAssets.dbAssets[assetName] = getIcon(
				os.path.join(
					imageDBLocation,
					OSProofName
				)
			)

			progBar.update(1)

	print(f'Loaded {totalAssets} assets in {(time.time() - startTime):.4f}s.')
