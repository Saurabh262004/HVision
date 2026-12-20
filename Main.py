import pygame as pg
from CMD import getArgs
import SharedAssets

def bootGUI():
	print('Running in GUI mode')

	import pg_extended as pgx
	from RuntimeScripts import customLoopProcess, closingSeq

	pg.display.init()

	refreshRates = pg.display.get_desktop_refresh_rates()

	fps = max(
		30,
		min(
			refreshRates[0] if refreshRates else 0,
			120
		)
	)

	print(f'FPS: {fps}')
	app = SharedAssets.app = pgx.Window('HVision', (1600, 900), customLoopProcess=customLoopProcess, fps=fps)

	app.openWindow()

	closingSeq()

def bootTUI():
	print('Running in TUI mode.')

	from CMD import TUI

	TUI()

def main():
	args = SharedAssets.args = getArgs()

	if args.force_update_db:
		print('Force updating database')

		from DBManagers.DBScripts.DBProtocols import DBProtocols
		DBProtocols.refreshDB()

	if args.no_gui:
		bootTUI()

	else:
		bootGUI()

if __name__ == '__main__':
	main()
