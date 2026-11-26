"""Build one long file of WPP Medium-variant projected & historical TFR by revision (proof the data runs).
Sources: CRAN source tarballs wpp2010/2012/2015/2017/2019 (data/tfrprojMed.txt, data/tfr.txt), GitHub PPgp/wpp2022 (tfrproj5dt.rda), UN WPP2024 CSV."""
import pandas as pd, pyreadr, numpy as np
rows=[]
for y in [2010,2012,2015,2017,2019]:
    for kind,f in [('proj','tfrprojMed.txt'),('est','tfr.txt')]:
        t=pd.read_csv(f'wpp_old/wpp{y}/data/{f}',sep='\t',comment='#')
        if 'name' not in t.columns: t=t.rename(columns={'country':'name'})
        m=t.melt(id_vars=['name','country_code'],var_name='period',value_name='tfr')
        m['vintage']=y; m['kind']=kind; rows.append(m)
d=list(pyreadr.read_r('wpp2022/tfrproj5dt.rda').values())[0]; c=list(pyreadr.read_r('wpp2022/countries.rda').values())[0]
m=d.merge(c,on='country_code')[['name','country_code','period','tfr']]; m['vintage']=2022; m['kind']='proj'; rows.append(m)
try:
    e=list(pyreadr.read_r('wpp2022/tfr5dt.rda').values())[0].merge(c,on='country_code'); e=e[['name','country_code','period','tfr']]; e['vintage']=2022; e['kind']='est'; rows.append(e)
except Exception as ex: print('2022 est skip',ex)
x=pd.read_csv('raw/WPP2024_Demographic_Indicators_Medium.csv.gz',low_memory=False)
x=x[['Location','LocID','Time','TFR','Variant']]
x=x.rename(columns={'Location':'name','LocID':'country_code','Time':'period','TFR':'tfr'})[['name','country_code','period','tfr']]
x['period']=x['period'].astype(str); x['vintage']=2024; x['kind']=np.where(x['period'].astype(float)<=2023,'est','proj'); rows.append(x)
out=pd.concat(rows,ignore_index=True); out.to_csv('wpp_vintages_tfr_medium_long.csv.gz',index=False)
print(out.groupby(['vintage','kind']).agg(n=('tfr','size'),countries=('country_code','nunique')))
