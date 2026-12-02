import numpy as np
import pandas as pd
import xarray as xr


sites_methanol = pd.read_csv('sites_methanol.txt')
print(sites_methanol)


#Experiment and simulation infor:
table_id = 'monthly'
experiment_id = 'transient2010s'

project_id = 'hyway'


member_id_list =  {'OsloCTM3v1-2':'r1',
                   'NorESM2-LM-C':'r1',
                   'EC-Earth3-AerChem':'r1',
                   'EMAC-DLR':'r5',
                   'LMDZ-INCA':'r2',
                   'CESM2-v212':'r2',
                   'GFDL-ESM4-c1':'r1',
                   'UKESM1-0-LL':'r1'}


model_id_list = ['OsloCTM3v1-2',
                 'NorESM2-LM-C',
                 'EC-Earth3-AerChem',
                 'EMAC-DLR',
                 'LMDZ-INCA',
                 'CESM2-v212',
                 'GFDL-ESM4-c1',
                 'UKESM1-0-LL']

year_period_list = {'EMAC-DLR':[2010,2019],
                    'NorESM2-LM-C':[2010,2019],
                    'LMDZ-INCA':[2010,2019],
                    'OsloCTM3v1-2':[2010,2019],
                    'CESM2-v212':[2010,2019],
                    'UKESM1-0-LL':[2010,2019],
                    'GFDL-ESM4-c1':[2010,2019],
                    'EC-Earth3-AerChem':[2010,2019]}



variable_id = 'ch3oh'


for mod, model_id in enumerate(model_id_list):
    print(model_id)
    
    member_id = member_id_list[model_id]

    #Model data
    path = '/projects/NS11106K/HYway/modelling_repository/'+model_id+'/'+experiment_id +'/'

    filename = variable_id+'_'+table_id+'_'+model_id+'_'+project_id + '_' +experiment_id+'_'+member_id+'_*.nc'
    print(path+filename)
    model_data = xr.open_mfdataset(path + filename)

    print(model_data)

    for sites in sites_methanol.index:
        code = sites_methanol['Code'].loc[sites]
        print(code)
        obslat = sites_methanol['latitude'].loc[sites]
        obslon = sites_methanol['longitude'].loc[sites]
        #To do alt. Can find vertical levels for all the models
        #for each of the stations first.
        #print(obslat)
        #print(obslon)

        idx = xr.open_dataset('zg' + '_' + model_id + '_' + code + '.nc')
        #print(sites)
        print(model_id)
        
        levidx = np.median(idx['zg'].values).astype(int)
        print(levidx)
        

        #if model_id == 'EMAC-DLR':
        #    site_ch3oh_mod = model_data['ch3oh'].sel(
        #    lat=obslat,
        #    lon=obslon,
        #    method='nearest'
        #    ).isel(lev=-1)
        #else:
        site_ch3oh_mod = model_data['ch3oh'].sel(
            lat=obslat,
            lon=obslon,
            method='nearest'
        ).isel(lev=levidx)
        
        filename = variable_id + '_' + model_id + '_' + code + '.nc'
        
        site_ch3oh_mod.to_netcdf(filename)
        


        
print('Done')

exit()
