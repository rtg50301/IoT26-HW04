# IoT26-HW04

## Code
[app.py](./app.py)
```py
from gpiozero import LED
from flask import Flask, render_template, request

app = Flask(__name__)

# Pin status for template data
pins = {
    23 : {'name' : 'GPIO 23', 'state' : 0},
    24 : {'name' : 'GPIO 24', 'state' : 0},
}

# LEDs
leds = {
    23 : LED(23),
    24 : LED(24)
}

# Main page
@app.route("/")
def main():
    # Read pin status and save
    for pin in pins:
        pins[pin]['state'] = 1 if leds[pin].is_active else 0
    templateData = {
        'pins' : pins
    }
    return render_template('main.html', **templateData)

# Change pin status page
@app.route("/<changePin>/<action>")
def action(changePin, action):
    changePin = int(changePin)
    deviceName = pins[changePin]['name']
    # Turn on/off selected pin
    if action == 'on':
        leds[changePin].on()
        message = "Turned " + deviceName + " on."
    else:
        leds[changePin].off()
        message = "Turned " + deviceName + " off."
    print(message)
    # Update pin status
    for pin in pins:
        pins[pin]['state'] = 1 if leds[pin].is_active else 0
    templateData = {
        'pins': pins
    }
    return render_template('main.html', **templateData)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=80, debug=True)

```
## Screenshot
![RPI Screenshot](./rpi_screenshot.png)
## Video
[YouTube Link](https://youtu.be/LROsxCZepOI)