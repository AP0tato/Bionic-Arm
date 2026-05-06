#!/bin/bash
IP=192.168.1.000

scp "$HOME/Documents/Bionic Arm/pi/main.c" pi@$IP:~/arm/
ssh pi@$IP "cd ~/arm && gcc main.c -o arm_receiver && echo 'Build successful'"
echo "Deployed to Pi"