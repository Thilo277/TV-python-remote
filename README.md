# TV-python-remote
This is a simple TV-Remote written in python. It fires up a simple webserver with one html file and translates POST Requests into virtual Keyboard inputs. Can be used to remote control KDE-Bigscreen.

## Installation
Only works on Linux

Packages needed for this: 
- [evdev](https://python-evdev.readthedocs.io/en/latest/tutorial.html#injecting-input)

## Usage
Run helper.sh and open the IP-Adress displayed in the notification on another device in your network.

## Warning
This is a very insecure way to make remote inputs to your machine! It uses unsecured POST Requests and directly translates them into Keyboard inputs.

Better only use this for a personal application in a secured network!

Also, be aware that opening the website on which the server is running can result in a very unhappy loop when pressing the enter button because of the browser repeating the last button press when pressing enter.