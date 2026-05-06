#!/bin/bash
IP=192.168.1.000

ssh pi@$IP "sudo apt-get update && sudo apt-get install -y build-essential && mkdir -p ~/arm"
echo "Pi setup done"