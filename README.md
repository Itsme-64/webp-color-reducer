# Usage
1) fill in the color whitelist
2) execute <code>python script.py input.webp output.webp</code>
<br>

# Info
* file paths are relative to the script
* script changes the color of all pixels that don't correspond with a whitelisted color, to the nearest whitelisted color
* Using a relatively simple yet large file I got about 1.5 million pixels per second using this script on my destian 15 laptop
