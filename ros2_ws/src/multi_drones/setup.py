from setuptools import find_packages, setup

package_name = 'multi_drones'

setup(
    name=package_name,
    version='0.0.1',

    packages=find_packages(exclude=['test']),

    data_files=[
        (
            'share/ament_index/resource_index/packages',
            ['resource/' + package_name]
        ),
        (
            'share/' + package_name,
            ['package.xml']
        ),
    ],

    install_requires=['setuptools', 'numpy'],

    zip_safe=True,

    maintainer='Equipe Projet 8',
    maintainer_email='',

    description=(
        'Simulation ROS 2 et comparaison des architectures '
        'centralisee et decentralisee'
    ),

    license='TODO',

    entry_points={
        'console_scripts': [
            'simulation_node = multi_drones.simulation_node:main',
            'central_node = multi_drones.central_node:main',
            'agent_node = multi_drones.agent_node:main',
        ],
    },
)