# Same Site 2025 Product Engineering Learning Activity
_fun with a raspberry pi_

Hello friends. If you're reading this, you either have too much time on your hands at work or you're a product engineer participating in our same site learning activity. Either way... Welcome! This little guide exists to walk you through the construction and setup of a tiny computer. Then it'll give you just enough context to be dangerous. Your tasks are to 1) build your tiny computer, 2) get it running, and 3) teach it to do something useful and/or cute.

## Supplies
Yinz each should have the same kit:
- 1 Raspberry Pi Zero 2w (with headers. those are important)
- 1 128x32 2.23" monochrome OLED bonnet (aka tiny screen)
- 1 two-piece plastic case for your Raspberry Pi
- 1 very short usb-c to micro usb cable (for powering the Pi with your laptop. very handy)
- 1 Gigastone 32gb micro-sd memory card, with a SD card adapter (which conveniently should plug right into your laptop)

Take a moment to make sure you have all the parts before you get started. Construction and software installation happens in 3 phases: software -> hardware -> software.

# Software 1, on your laptop
1. Download and install the [Raspberry Pi Imager](https://www.raspberrypi.com/software/).
1. Insert the micro-sd memory card into the SD card adapter.
<br>![](images/000.jpeg)
1. Insert the SD card adapter into the SD card slot of your laptop
1. Click `Allow` in the prompt so macos will mount the SD card.
<br>![](images/001.png)
1. Run the Raspberry Pi Imager.
1. Ok here's where it can get a little tricky. You'll need to select the correct device, operating system, and storage. And then apply a few OS customizations...
   1. for **Device** choose **Raspberry Pi Zero 2 W**
   2. for **OS** choose _Raspberry Pi OS (other)_ then **Raspberry Pi OS Lite (64-bit)**
   3. for **Storage** choose **Apple SDXC Reader Media**
1. Imager should look like this:
<br>![](images/003.png)
1. Click _Next_
1.  In the subsequent modal, click **EDIT SETTINGS**
1.  Starting with the _General_ tab...
    1.  Check `Set Hostname` and give your tiny Pi a **Unique, Distinct** hostname. It'll cause all kinds of network problems if the names collide. Pro tip though... make it easy to type.
    2.  Check `Set username and password` and provide an easy to remember, easy to type combo. You'll be typing them a lot.
    3.  Check `Configure wireless LAN` and provide the network SSID and Password: TBD
<br>![](images/004.png)
1.  Click into the _Services_ tab and check `Enable SSH`. You can provide public-key auth if you want, but I'm gonna be lazy and just use password authentication.
<br>![](images/005.png)
1.  Click **SAVE** at the bottom of the screen.
1.  You should see the same modal as before. This time, click **YES**
1.  Which will give you YET ANOTHER MODAL. 🙃 Click **YES** again.
1.  You'll probably have to explicitly allow the Imager to write to the SD card. Click allow, give it your password, whatevs else it wants. Except blood. Never give a computer your blood.
1.  Imaging shouldn't take long. This is a good moment to freshen up your drink or grab some snackies.
<br>![](images/006.png)
1.  Oh heck it worked. You can quit the imager, and remove the SD card. Set it aside for a moment because now it's...
<br>![](images/007.png)

# Time for the fun part -- Assembling the hardware!
Everything is designed to snap together. Please be gentle though; these parts are tough but not indestructible (and I didn't bring any extras). If you're not sure how something fits together, please put a hand up to get some help.
1. Start with the black plastic case. Separate the transparent lid from the black body of the case, then pop out the pin head cover from the transparent lid. Like this:
<br>![](images/011.jpeg)
1. Next, unbox your Raspberry Pi and line it up with the black plastic case like in the photo. Note the cutouts for all the ports:
<br>![](images/012.jpeg)
1. Lightly place your Pi into the case so that plastic pegs line up with the mounting holes on the Pi. Press down on the corners of the Pi gently to seat it into the case.
<br>![](images/013.jpeg)
1. Next, pop the transparent lid onto the case, ensuring the GPIO pins are poking through the plastic top.
<br>![](images/014.jpeg)
<br>![](images/014a.jpeg)
1. Extract the micro-sd card from the SD card adapter and gently insert it, label side up, into the micro-sd slot on the Pi.
<br>![](images/015.jpeg)
<br>![](images/015a.jpeg)
1. Carefully position the tiny screen onto the GPIO pins such that the screen is covering most of the Pi. The pins bend easily (you can see I bent a couple in the photos below), so be careful when seating the screen. Take a moment to ensure you've got all the pins slotted before attempting to fully seat the bonnet.
<br>![](images/016.jpeg)
<br>![](images/016a.jpeg)
1. Press carefully but firmly around the edges of the screen to seat into the pins fully. Go slow. **Note: There will still be a tiny bit of pins visible once the screen is seated. Don't force it further.**
<br>![](images/017.jpeg)
<br>![](images/017a.jpeg)
1. Plug the micro-usb side of the included (very short) usb cable into the right-most (when facing you) usb port on the Pi. Plus the usb-c side of the cable into your laptop (or phone charger or whatever). When connected to power, a green LED on the Pi should light up. If it doesn't take a minute to review these steps and ensure each piece is seated firmly. If you're still LED-less, put a hand up for some help.
<br>![](images/018.jpeg)
<br>![](images/018a.jpeg)

# Software 2: sudo electric boogaloo
1. Ok, the first boot of your tiny computer takes a minute or so. Subsequent boots are faster, but just be patient with this first one. _Eventually_, you should be able to see your lil' guy on the network with a basic ping like `ping taco.local`
<br>![](images/020.png)
2. Once you can ping, it's time to connect for realsies. Start a `ssh` session on your device with `ssh <user>@<host>.local`; provide your password and you should be in.
<br>![](images/021.png)
3. Let's start by enabling I2C support on the pi. That's what will let us interact with the OLED bonnet.
   1. From your ssh session, run `sudo raspi-config`
   2. Use your arrow keys to navigate to **Interface Options** and press enter.
   <br>![](images/022.png)
   3. Next, arrow key to **I5 I2C** and press enter.
   <br>![](images/023.png)
   4. Would we like to enable I2C? Yes! Yes we would.
   <br>![](images/024.png)
   5. Cool.
   <br>![](images/025.png)
   6. That's all we need to do here, so right-arrow to **Finish** and press enter.
   <br>![](images/026.png)
4. (optional but recommended -- if we're pressed for time skip to the next step) Now let's install OS updates with `apt`:
   1. start with `sudo apt-get update`
   2. follow up with `sudo apt-get upgrade`
   <br>![](images/027.png)
   3. Now your operating system is fully up to date. Look at you, being all prepared. This will take a few minutes. I don't know if you really _need_ more coffee, buuuuut if you _want_ more coffee...
   4. If prompted for a choice about keeping or replacing a config or ini file, opt to keep it, which is usually the default choice.
5. Install yourself a python package manager with `sudo apt-get install python3-pip`.
6. In one of my three test builds, some core fonts were missing. Let's not take a chance. Ensure they're available by running `sudo apt install fonts-dejavu-core`.
7. Next, you'll need to install a couple of python package/dependency to interface with the OLED bonnet. Install with `sudo pip3 install adafruit-circuitpython-ssd1305 Pillow --break-system-packages`. 
   - You'll notice I don't give a damn about system packages. You're not the boss of me, tiny computer. Maybe that's not for you. Maybe you want to take the time to create a venv (virtual environment) for your little snake friends. That's ok if you do, but it's not covered in this guide.

## And that's it
At this point you should be ready to run any of the code in the `examples` directory. The easiest way to do that is to copy the whole dang folder to the Pi.
1. Open another tab/window/terminal session on your laptop and copy the sample code to the Pi. FWIW, I'm assuming your working directory is the root of this repo. If not, navigate there first. Then run `scp -r ./examples <user>@<host>.local:~/`
  <br>![](images/028.png)
1. Now you can run the examples! In your ssh session on the Pi, navigate to `~/examples` and try out the samples:
   - `python hello_world.py` -- a simple test to ensure you have the necessary deps and your hardware is setup correctly
   - `python crawl.py` -- make it move
   - `python stats.py` -- an example of how to reach out to other processes to make a wee system reporter
   - `python weather.py` -- use `curl` to snag some weather details from the internet

# Appendix

## Remote dev ergonomics
Getting code to your little Pi is easy enough, but it can get a bit tedious if you're doing a bunch of wee little changes and wanting to run them on the device. Fortunately, you've got some options. Here's two:

### Work directly on the Pi
Brush off those `vim` or `nano` skills and write code directly on the device over your ssh session. I've also heard good things about [`micro`](https://micro-editor.github.io/).

### Mount a directory from your Pi onto your Mac.
This is slightly more involved, but with a bit of `brew` magic, you can mount a directory from your Pi directly onto your Mac, then interact with it like any other directory (more or less; it ain't perfect), including using your favorite editor to write and save code right onto the Pi. Here's the tl;dr version of doing that:
1. On your Pi, make a directory for your code: `mkdir ~/code`
2. On your Mac, install a few packages with `brew`:
  - `brew tap macos-fuse-t/homebrew-cask`
  - `brew install fuse-t fuse-t-sshfs`
3. On your Mac, make a directory to use as a local mount point: `mkdir ~/picode`
4. Mount the Pi's directory: `sshfs jey@taco.local:/home/jey/code ~/picode`
5. Go there: `cd ~/picode`
6. yay

Now, your Mac should be able to see and interact with that directory and the files it contains for as long as your Pi is on the network.

## Handy links
- https://github.com/chubin/wttr.in#one-line-output
- https://pillow.readthedocs.io/en/stable/reference/ImageFont.html
- https://github.com/adafruit/Adafruit_CircuitPython_SSD1305
