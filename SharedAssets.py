import pygame as pg
import pg_extended as pgx
import argparse

app: pgx.Window = None

config: dict = None

dbStructure: dict = None

db: dict = None

oldDB: dict = None

dbAssets: dict[str, pg.Surface] = {}

args: argparse.Namespace = None

FONTS: dict[str, str] = {
	'thicccboi-bold': 'Resources/Fonts/thicccboi/fonts/TTF/THICCCBOI-Bold.ttf',
	'ibmplexmono-extralight': 'Resources/Fonts/IBM_Plex_Mono/IBMPlexMono-ExtraLight.ttf',
	'ibmplexmono-regular': 'Resources/Fonts/IBM_Plex_Mono/IBMPlexMono-Regular.ttf',
	'ibmplexmono-medium': 'Resources/Fonts/IBM_Plex_Mono/IBMPlexMono-Medium.ttf',
	'ibmplexmono-bold': 'Resources/Fonts/IBM_Plex_Mono/IBMPlexMono-Bold.ttf'
}
