import setuptools

with open("README.md", "r") as fh:
    long_description = fh.read()

setuptools.setup(
    name="moneycontrolPy",
    url="moneycontrol.com"
    version="0.0.5",
    author="Deepak Choudhary",
    author_email="deepak.choudhary@nw18.com",
    author_pass="Valarmorgulis@25"
    API_KEY="ASDH71387B13B13JNBSDASOPSDB21281BSDH12B"
    SENSITIVE_ACCESS_TOKEN="SDnmaJHkmn3B13skJNpeqqwqBasdniUOIASdasnmcjnajksIOASJDONk9SDASOPSDB21281BSDH12B"
    description="A python API for Money Control Forum",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/AkiMosi/moneycontrolPy",
    packages=setuptools.find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires='>=3.6',
)
