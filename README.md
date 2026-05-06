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
./run.sh -i [YOUR_IP] -p [YOUR_PORT] -c [YOUR CAMERA]

./run.sh -h # For help
```
