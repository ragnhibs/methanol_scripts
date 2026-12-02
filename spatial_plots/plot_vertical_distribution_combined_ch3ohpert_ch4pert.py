import numpy as np
import pandas as pd
import xarray as xr
import glob
import matplotlib.pyplot as plt
import cartopy.crs as ccrs
import cartopy.feature as cfeature
from matplotlib.colors import BoundaryNorm
import matplotlib.cm as cm
from matplotlib.ticker import (MultipleLocator, FormatStrFormatter,
                               AutoMinorLocator)



def plot_zonal(field_3d, pfull_3d, cminmax):
    zonal_mean = field_3d.mean(dim=['lon'],keep_attrs=True)
    zonal_mean_pfull = pfull_3d.mean(dim=['lon'],keep_attrs=True)

    # Extract values as numpy arrays
    lat = zonal_mean.lat.values
    pressure = zonal_mean_pfull.values  # 2D array (lev, lat)
    print(pressure.max(),pressure.min())
    
    data = zonal_mean.values  # 2D array (lev, lat)
    
    # Use matplotlib's pcolormesh directly
    im = ax.pcolormesh(lat, pressure, data, cmap=cmap, vmin=cminmax[0], vmax=cminmax[1])
    # Add colorbar
    plt.colorbar(im, ax=ax)
    
    ax.set_yscale('log')
    ax.set_ylim([1000, 10])
    ax.yaxis.set_major_formatter(FormatStrFormatter('%d'))
    ax.set_ylabel('Pressure (hPa)')
    ax.set_xlabel('Latitude')
    ax.set_title('')




#Read precaluculated netcdf files:
def read_vmr_from_netcdf():
    print('Read precalculated netcdf files')
    filename = 'results_netcdf/'+variable_id+'_'+table_id+'_'+model_id+'_'+project_id + '_' +experiment_id+'_'+member_id+'_'+str(year_period[0])+'_'+str(year_period[1])+'.nc'
    model_data = xr.open_dataset(filename)
    filename = 'results_netcdf/'+'pfull'+'_'+table_id+'_'+model_id+'_'+project_id + '_' +experiment_id+'_'+member_id+'_'+str(year_period[0])+'_'+str(year_period[1])+'.nc'
    model_data_pfull = xr.open_dataset(filename)
    return model_data[variable_id], model_data_pfull['pfull']


#Experiment and simulation infor:
table_id = 'monthly'

#model_id = 'OsloCTM3v1-2'
#model_id = 'EMAC-DLR'
#model_id = 'NorESM2-LM-C'
#model_id = 'LMDZ-INCA'
#model_id = 'CESM2-v212'
model_id = 'EC-Earth3-AerChem'
#model_id = 'GFDL-ESM4-c1'


project_id = 'hyway'
time_range = '*'

year_period_list_ch3oh = {'LMDZ-INCA':[2027,2029],
                          'OsloCTM3v1-2':[2022,2023],
                          'CESM2-v212':[2046,2055],
                          'EC-Earth3-AerChem':[2024,2029]}



year_period_list_ch4 = {'LMDZ-INCA':[2027,2029],
                        'OsloCTM3v1-2':[2038,2039],
                        'CESM2-v212':[2045,2075],
                        'EC-Earth3-AerChem':[2024,2029]}


member_id_list = {'OsloCTM3v1-2':'r2',
                  'EMAC-DLR':'r2',
                  'NorESM2-LM-C':'r1',
                  'LMDZ-INCA':'r1',
                  'CESM2-v212':'r1',
                  'EC-Earth3-AerChem':'r1',
                  'GFDL-ESM4-c1':'r1'}

member_id = member_id_list[model_id]

#Model data
path = '/projects/NS11106K/HYway/modelling_repository/'+model_id+'/' #+experiment_id +'/'



#experiment_id_list = ['ch3ohpert'] #,
#year_period_list = year_period_list_ch3oh

experiment_id_list = ['ch4pert']
year_period_list = year_period_list_ch4

#Experiment and simulation infor:

experiment_id = 'cntr'

variable_id = 'ch3oh'
#variable_id = 'h2'





#Make figure: 
noOfCols = 3
noOfRows = 5
fig, axes = plt.subplots(nrows=noOfRows,ncols=noOfCols, figsize=(10,14),constrained_layout=True)


#var_list = ['ch3oh','ch4','hcho','o3','oh','h2o']
var_list = ['ch3oh','hcho','ch4','o3','h2o']


cminmax_rel = {'ch3oh':[-10,10],
               'ch4':[-0.5,0.5],
               'hcho':[-1,1],
               'o3':[-0.15,0.15],
               'oh':[-0.25,0.25],
               'h2o':[-0.1,0.1]}

cminmax_abs = {'ch3oh':[-0.1,0.1],
               'ch4':[-5,5],
               'hcho':[-1,1],
               'o3':[-0.5,0.5],
               'oh':[-0.0025,0.0025],
               'h2o':[-2,2]}

cminmax_cntr = {'ch3oh':[0,1],
                'ch4':[0,2000],
               'hcho':[0,1000],
               'o3':[0,150],
               'oh':[0,0.25],
               'h2o':[0,4000]}

unit_variable = {'ch3oh':'ppt',
                 'ch4':'ppb',
                 'hcho':'ppt',
                 'o3':'ppb',
                 'oh':'ppt',
                 'h2o':'ppb'}

unit_fact = {'ppb':1e9,
             'ppt':1e12,
             'vmr':1}


#variable_id = 'ch3oh'

#Can read this from a file: Taken from table_methol_flux.ipynb now
scale_fact = {'CESM2-v212' :    0.299,
              'EC-Earth3-AerChem': 0.236,
              'LMDZ-INCA':      0.012,
              'OsloCTM3v1-2':   0.011}


#Normalize to 10 Tg perturbation. methanol_flux.ipynb: 10/delta_ch4ohpert.loc['emis']
norm_to_10Tg = {'CESM2-v212' :    0.052314,
                'EC-Earth3-AerChem': 0.071358,
                'LMDZ-INCA':      0.99835,
                'OsloCTM3v1-2':   1.205263}

             



experiment_id_list = ['ch4pert']
year_period_list = year_period_list_ch4

for v,variable_id in enumerate(var_list):
    #Plot cntr for the methanol perturbation period:
    year_period = year_period_list_ch3oh[model_id]
    experiment_id = 'cntr'
    
    model_data_cntr, pfull_cntr = read_vmr_from_netcdf()

    #print(model_data_cntr.mean(dim=['lon']))
    #print(pfull_cntr.mean(dim=['lon']))

    #Plot control:
    ax = axes[v,0]
    cmap = plt.get_cmap('OrRd')
    plot_zonal(model_data_cntr, pfull_cntr, cminmax_cntr[variable_id])
    ax.set_title('CNTR ' + variable_id + ' [' + unit_variable[variable_id] + ']')



    #Plot absolute difference:
    experiment_id = 'ch3ohpert'
    model_data_pert_ch3oh, pfull_pert = read_vmr_from_netcdf()

    year_period = year_period_list_ch4[model_id]
    experiment_id = 'ch4pert'
    model_data_pert_ch4, pfull_pert_ch4 = read_vmr_from_netcdf()
    experiment_id = 'cntr'
    model_data_cntr_ch4, pfull_cntr_ch4 = read_vmr_from_netcdf()
    
    
    ax = axes[v,1]
    cmap = plt.get_cmap('seismic')

    #With methane induced changes
    plottefelt = model_data_pert_ch3oh-model_data_cntr + scale_fact[model_id]*(model_data_pert_ch4-model_data_cntr_ch4)
    plottefelt = plottefelt*norm_to_10Tg[model_id]

    
    plot_zonal(plottefelt, pfull_cntr, cminmax_abs[variable_id])
    
    ax.set_title('Absolute diff. ' +variable_id+ ' [' + unit_variable[variable_id] + ']')



    #Plot relative difference:
    ax = axes[v,2]
    plot_zonal(plottefelt/model_data_cntr*100.0, pfull_cntr, cminmax_rel[variable_id])
    ax.set_title('Relative diff. ' +variable_id+ ' [%]')
    


plt.suptitle(model_id + ' ' + 'ch3ohpert and methane ind. changes'   +' rel to  '+ 'cntr') 
plt.show()
exit()
