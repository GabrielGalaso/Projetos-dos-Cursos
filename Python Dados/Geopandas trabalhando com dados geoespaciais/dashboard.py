import geopandas as gpd
import pandas as pd
from shapely import Point

url = 'https://github.com/alura-cursos/curso_geopandas/raw/main/dados/RJ_Municipios_2022.shp'
url1 = 'https://raw.githubusercontent.com/alura-cursos/curso_geopandas/main/dados/dados.csv'

rj = gpd.read_file(url)
df = pd.read_csv(url1,sep='\t')

rj.head()

rj.plot(color='white', edgecolor='black')

rj = rj[rj['NM_MUN']=='Rio de Janeiro']

pontos_geometricos = [Point(x) for x in zip(df['Longitude'],df['Latitude'])]

crs = {'proj': 'latlong', 'ellps':'WGS84', 'datum': 'WGS84','no_defs':True}
geo_dados = gpd.GeoDataFrame(df, crs=crs, geometry=pontos_geometricos)

rj = rj.to_crs('+proj=utm +zone=23 +south +ellps=GRS80 +towgs84=0,0,0,0,0,0,0 +units=km +no_defs')

geo_dados = geo_dados.to_crs('+proj=utm +zone=23 +south +ellps=GRS80 +towgs84=0,0,0,0,0,0,0 +units=km +no_defs')