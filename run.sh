#!/bin/bash

PI_IP=192.168.1.XXX

echo "Starting Pi receiver..."
ssh pi@$PI_IP "~/arm/arm_receiver" &   # run in background
SSH_PID=$!

sleep 1  # give Pi a moment to start listening

echo "Starting gesture detection..."
cd "/Users/Ali/Documents/Bionic Arm"
source .venv/bin/activate
python3 detector.py | ./build/gesture_sender

# When you quit (Ctrl+C), also kill the Pi receiver
kill $SSH_PID