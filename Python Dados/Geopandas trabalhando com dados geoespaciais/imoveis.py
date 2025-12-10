import pandas as pd
from shapely import Point
import geopandas as gpd

url = 'https://raw.githubusercontent.com/alura-cursos/curso_geopandas/main/dados/dados.csv'

df = pd.read_csv(url,sep='\t')

pontos_geometricos = [Point(x) for x in zip(df['Longitude'],df['Latitude'])]

crs = {'proj': 'latlong', 'ellps':'WGS84', 'datum': 'WGS84','no_defs':True}
geo_dados = gpd.GeoDataFrame(df, crs=crs, geometry=pontos_geometricos)

geo_dados.plot(alpha=0.2)