# MaskMe
*MaskMe* is a python utility meant to make the obfuscation of people's faces, license plates, etc. more seamless and automated.

## Features:
- Image & Video Processing
- Obfusication of Faces, License Plates, and more

## Usage
*MaskMe* features several flags and modes that together help make this utility even more useful.

Below is a full list of possible Modes and Flags:
```bash
Modes:
"--image" or "--img" - for image processing
"--video" or "--vid" - for video processing

Flags:
"--fast" - downscales videos* to make processing twice as fast
```
*downscaling half the videos resoloution; by defualt, zero downscaling is applied without explicetly including a flag

## Installation of Dev Environment
First, one must clone the repo:
```bash
git clone https://github.com/TechNerd64/MaskMe.git
```
Next, you must "cd"/navigate into the dev directory
```bash
cd MaskMe
```
Or, just double click on the folder and open in VSCode (or your IDE of choice)

## Running Compiled Release
TODO


## Why did I make this?
### Short answer: 
cause I'm building for Phantom :P

### Long Answer:
Youtubers and other content creators have to blur and obscure children and adults faces to protect their liknesses, but this can be a tedious process for and editor, so *MaskMe* hopes to fix that.  *MaskMe* automates the detection and obfuscation of people's likenesses.  Additionally, I disagree with the idea mass surveillance like Flock, so I wanted to make a program that does the opposite of survey -> anonymises.

## Credits:
*MaskMe* uses the OpenCV AI system to detect objects and generate specific object "landmarks".