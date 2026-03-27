# first code trying to use optiland

import numpy as np
from optiland import optic, fileio, analysis, optimization
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Qt5Agg')

thorlabs_doublets_50 = fileio.load_zemax_file(r"C:\Local Documents\Python Projects\OpticalDesign\thorlabs_design_files\AC254-050-C-ML-Zemax-ZMX.zmx")
thorlabs_doublets_200 = fileio.load_zemax_file(r"C:\Local Documents\Python Projects\OpticalDesign\thorlabs_design_files\AC254-200-C-ML-Zemax-ZMX.zmx")

# print(thorlabs_doublets_200.info())
# thorlabs_doublets_200.draw(num_rays=6)
# plt.show()

setup = optic.Optic()
setup.add_surface(index=0, radius=np.inf, thickness=20)

# # 50mm achromat
# setup.add_surface(index=1, surface_type='paraxial', thickness=100, f=20)
# setup.add_surface(index=2, radius=22.94, thickness=9, material='N-LAK22', aperture=(11.43 * 2), is_stop=True)
# setup.add_surface(index=3, radius=-25.88, thickness=1.8, material='N-SF6HT', aperture=(9.6907 * 2))
# setup.add_surface(index=4, radius=194.54, thickness=40.9413, aperture=(9.4199 * 2))

# 200mm achromat
setup.add_surface(index=1, surface_type='paraxial', thickness=200, f=20)
setup.add_surface(index=2, radius=70, thickness=4, material='N-LAK22', aperture=(11.43 * 2), is_stop=True)
setup.add_surface(index=3, radius=-95.94, thickness=3, material='N-SF6HT', aperture=(11.1767 * 2))
setup.add_surface(index=4, radius=274.31, thickness=193.071, aperture=(11.0274 * 2))
setup.add_surface(index=5, radius=np.inf)

setup.set_aperture(aperture_type='objectNA', value=0.21)

setup.set_field_type(field_type='object_height')
setup.add_field(y=0)
setup.add_field(y=0.092)
# setup.add_field(y=(0.092 * 2))
# setup.add_field(y=(0.092 * 3))
# setup.add_field(y=(0.092 * 4))
# setup.add_field(y=(0.092 * 5))
# setup.add_field(y=(0.092 * 6))
# setup.add_field(y=(0.092 * 7))
# setup.add_field(y=(0.092 * 8))

setup.add_wavelength(value=1.55, is_primary=True)

setup.image_solve()

# problem = optimization.OptimizationProblem()
# input_data = {
#     'optic': setup,
#     'surface_number': 0,
#     'Hx': 0,
#     'Hy': 0.7,
#     'num_rays': 5,
#     'wavelength': 1.55,
#     'distribution': 'hexapolar',
# }
# problem.add_operand(operand_type='rms_spot_size', target=0, weight=1, input_data=input_data)
# problem.add_variable(setup, 'thickness', surface_number=1)
# problem.add_variable(setup, 'thickness', surface_number=4)
# optimizer = optimization.OptimizerGeneric(problem)
# optimizer.optimize(tol=1e-6)
# print(problem.info())

setup.draw()
plt.tight_layout()
plt.show()

spot = analysis.SpotDiagram(setup)
spot.view(add_airy_disk=True)
plt.tight_layout()
plt.show()

spot_sizes = analysis.encircled_energy.EncircledEnergy(setup)
print(spot_sizes.rms_spot_radius())
print(spot_sizes.geometric_spot_radius())
print(spot_sizes.centroid())
spot_sizes.view()
plt.show()
