import pg_extended as pgx
from DBManagers.DBScripts.DBProtocols import DBProtocols
from DBManagers.DBScripts.InternalUpdates import InternalUpdates
from RuntimeScripts.FirstUpdate import firstUpdate
import SharedAssets

def customLoopProcess():
	window: pgx.Window = SharedAssets.app

	if window.firstUpdate:
		firstUpdateStatus = firstUpdate()

		print(f'Available systems: {list(window.systems.keys())}')
		print(f'Active systems: {list(window.activeSystems.keys())}')

		for system_id, system in window.systems.items():
			print(f'\n{system_id}: ')
			for element_id in system.elements.keys():
				print(f'-  {element_id}')

		if not firstUpdateStatus:
			Exception('You fucked up bad...')

	if DBProtocols.dbEventCheck('DBUpdate'):
		print('Updating Internal Database...')
		InternalUpdates.updateInternalDB()

		if 'GCList' in window.customData:
			InternalUpdates.updateGCList()

		print('Internal Database Updated Successfully')
