"""
Xi Coin Setup Configuration
"""

from setuptools import setup, find_packages

setup(
    name='xi-coin',
    version='1.0.0',
    description='Xi Coin: Quantum-Resistant Decentralized Cryptocurrency',
    author='Xi Coin Foundation',
    author_email='dev@xicoin.net',
    url='https://github.com/xi-coin/xi-coin',
    packages=find_packages(),
    install_requires=[
        'cryptography>=41.0.0',
        'pycryptodome>=3.19.0',
    ],
    python_requires='>=3.8',
    entry_points={
        'console_scripts': [
            'xi-coin=src.xi_node:main',
        ],
    },
    classifiers=[
        'Development Status :: 4 - Beta',
        'Intended Audience :: Developers',
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
        'Topic :: Software Development :: Libraries :: Python Modules',
        'Topic :: Internet',
    ],
)
