import pg_extended as pgx

from UI.Systems.Nav import Sidebar
from UI.Systems.Home import getHome
from UI.Systems.DBUpdateIndicator import getIndicator
from UI.Systems.Genshin.DBSystems import CDBList as GCDBList
from UI.Systems.Genshin.DBSystems import CSearchFilters as GCDBFilters
from UI.Systems.Genshin.DBSystems import WDBList as GWDBList
from UI.Systems.Genshin.DBSystems import WSearchFilters as GWDBFilters
from UI.Systems.Genshin import GINav
import SharedAssets

Z_HOME = 0
Z_GCDB_LIST = 1
Z_GCDB_FILTERS = 2
Z_GWDB_LIST = 3
Z_GWDB_FILTERS = 4
Z_DB_INDICATOR = 10
Z_GI_NAV = 999
Z_NAV = 1000

def setupSystems():
	window: pgx.Window = SharedAssets.app

	home = getHome()
	window.addSystem(home, 'Home')
	window.setSystemZ('Home', Z_HOME)

	navSystem = Sidebar.getSystem()
	window.addSystem(navSystem, 'Nav')
	window.setSystemZ('Nav', Z_NAV)

	dbIndicator = getIndicator()
	window.addSystem(dbIndicator, 'dbIndicator')
	window.setSystemZ('dbIndicator', Z_DB_INDICATOR)

	GINavSystem = GINav.getGINav()
	if GINavSystem:
		window.addSystem(GINavSystem, 'GINav')
		window.setSystemZ('GINav', Z_GI_NAV)

	GCDBListSystem = GCDBList.getSystem()
	if GCDBListSystem:
		window.addSystem(GCDBListSystem, 'GCDBList')
		window.setSystemZ('GCDBList', Z_GCDB_LIST)

	GCDBFiltersSystem = GCDBFilters.getSystem()
	if GCDBFiltersSystem:
		window.addSystem(GCDBFiltersSystem, 'GCDBFilters')
		window.setSystemZ('GCDBFilters', Z_GCDB_FILTERS)

	GWDBListSystem = GWDBList.getSystem()
	if GWDBListSystem:
		window.addSystem(GWDBListSystem, 'GWDBList')
		window.setSystemZ('GWDBList', Z_GWDB_LIST)

	GWDBFilters_system = GWDBFilters.getSystem()
	if GWDBFilters_system:
		window.addSystem(GWDBFilters_system, 'GWDBFilters')
		window.setSystemZ('GWDBFilters', Z_GWDB_FILTERS)

	SharedAssets.app.activateSystems(['Nav', 'Home'])
