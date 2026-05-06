#!/bin/bash

PI_IP=192.168.1.000
PORT=5000
CAMERA=0

while getopts "i:p:c:h" flag; do
    case $flag in
        i) PI_IP=$OPTARG ;;
        p) PORT=$OPTARG ;;
        c) CAMERA=$OPTARG ;;
        h)  echo "Usage: ./run.sh [-i pi_ip] [-p port] [-c camera]"
            echo "  -i  Pi IP address   (default: $PI_IP)"
            echo "  -p  UDP port        (default: $PORT)"
            echo "  -c  Camera index    (default: $CAMERA)"
            exit 0
            ;;
        ?)
            echo "Unknown flag. Use -h for help."
            exit 1
            ;;
    esac
done

ssh pi@$PI_IP "sudo apt-get update && sudo apt-get install -y build-essential && mkdir -p ~/arm"
echo "Pi setup done"

scp "$HOME/Documents/Bionic Arm/pi/main.c" pi@$PI_IP:~/arm/
ssh pi@$PI_IP "cd ~/arm && gcc main.c -o arm_receiver && echo 'Build successful'"
echo "Deployed to Pi"

echo "Starting Pi receiver..."
ssh pi@$PI_IP "~/arm/arm_receiver -p $PORT" &   # run in background
SSH_PID=$!

sleep 1  # give Pi a moment to start listening

echo "Starting gesture detection..."
cd "/Users/Ali/Documents/Bionic Arm"
source .venv/bin/activate
python client/main.py -c $CAMERA | ./build/gesture_sender

# When you quit (Ctrl+C), also kill the Pi receiver
kill $SSH_PID