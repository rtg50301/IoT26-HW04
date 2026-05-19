#
#
# Test for web server
#
#
from gpiozero import LED
from flask import Flask, render_template, request

app = Flask(__name__)

pins = {
    23 : {'name' : 'GPIO 23', 'state' : 0},
    24 : {'name' : 'GPIO 24', 'state' : 0},
}

leds = {
    23 : 0,
    24 : 0,
}

@app.route("/")
def main():
    for pin in pins:
        pins[pin]['state'] = leds[pin]
    templateData = {
        'pins' : pins
    }
    return render_template('main.html', **templateData)

@app.route("/<changePin>/<action>")
def action(changePin, action):
    changePin = int(changePin)
    deviceName = pins[changePin]['name']
    if action == 'on':
        leds[changePin] = 1
        message = "Turned " + deviceName + " on."
    else:
        leds[changePin] = 0
        message = "Turned " + deviceName + " off."
    print(message)
    for pin in pins:
        pins[pin]['state'] = leds[pin]
    templateData = {
        'pins': pins
    }
    return render_template('main.html', **templateData)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=80, debug=True)

        