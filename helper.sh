#!/bin/bash

notify-send -t 0 -a "helper.sh" "Started successfully" "$(ip addr | grep inet | sed -n '3p')"

python ./backend.py
