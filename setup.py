from setuptools import setup, find_packages

# Read the contents of your README file for the long description
with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="qrgen",
    version="0.1.0",
    author="Khush7Chauhan",  
    author_email="your.email@example.com",
    description="A powerful terminal-based QR code generator and manager.",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/Khush7Chauhan/QRGen",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Environment :: Console",
    ],
    python_requires=">=3.6",
    install_requires=[
        "qrcode[pillow]>=7.0.0",
        "pillow>=9.0.0",
        "opencv-python-headless>=4.0.0",
    ],
    entry_points={
        "console_scripts": [
            "qrgen=qrgen.cli:main",
        ],
    },
)