from setuptools import setup, find_packages

setup(
    name='converter',
    version='1.0.0',
    description='A unit conversion library for time, mass, length, temperature, and more',
    author='Amir',
    packages=find_packages(),
    include_package_data=True,
    install_requires=[],
    classifiers=[
        'Programming Language :: Python :: 3',
        'Operating System :: OS Independent',
    ],
)
