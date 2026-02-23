import pyvisa
import numpy as np
import matplotlib.pyplot as plt
from time import strftime, sleep

folder = r'C:\osa_data'
measurement_id = 'ONLY_NLSOA_ON'
GPIB = 4

# Connect
rm = pyvisa.ResourceManager()
osa = rm.open_resource(f"GPIB::{GPIB}::INSTR")

print("OSA found. Initializing...")

# Parameters
ctrwl = 1560.83
span = 16.0
res = 0.01

# Configure OSA
osa.write(f'CTRWL{ctrwl}')
osa.write(f'SPAN{span}')
osa.write(f'RESLN{res}')
osa.write('REFL-20,LSCL10.0,SMID')
osa.write('RPT')
osa.write('PKSR')

sleep(2)

# Get data
y = np.array(osa.query_ascii_values('LDATA'))
x = np.array(osa.query_ascii_values('WDATA'))

print(f"Points acquired: {len(x)}")

# Save data
filename = strftime(f"{measurement_id}_%Y%m%d_%H%M") + ".txt"
np.savetxt(folder + filename, np.column_stack((x, y)))

print("Data saved.")

# Plot
plt.figure()
plt.plot(x, y)
plt.xlabel('Wavelength (nm)')
plt.ylabel('Magnitude (dBm)')
plt.grid(True)
plt.title(measurement_id)

pngname = strftime(f"{measurement_id}_%Y%m%d_%H%M") + ".png"
plt.savefig(folder + pngname)
plt.show()

print("Done.")
