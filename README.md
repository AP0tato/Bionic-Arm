# Bionic arm code

## Requirments

### Download python 3.12

``` bash
# Macos
brew install python@3.12

# If it doesn't work on apple silicon
arch -arm64 brew install python@3.12
```

### Setting up venv

``` bash
/opt/homebrew/opt/python3.12 -m venv .venv
source .venv/bin/acitvate
```

### Downloading libraries

``` bash
pip install mediapipe opencv-python
```

### Running

``` bash
# In the following files, change the ip to that of the rasberry pi's
./setup.sh
./deploy.sh
./run.sh
```
