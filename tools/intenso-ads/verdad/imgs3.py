import imgs2; from imgs2 import *
ED=("Edit the first image. Replace ONLY the perfume bottle with the perfume bottle of the second image (the INTENSO bottle: tall slim rectangular clear glass, pale golden perfume, black spray pump on top, label with a gold S-shaped logo and the word INTENSO), copied exactly, same proportions, upright, label facing the camera. "
"Its base stands on exactly the same spot, its total height is about 46% of the frame height, centred where the old bottle was. The original bottle disappears completely, also from any reflection. The scene, background, light, colours, framing and camera stay identical to the first image; the new bottle takes the light of the scene, with natural contact shadow and reflections. ")
INT5=("five identical-shape INTENSO perfume bottles in a row, copied exactly from the two reference images of bottles (tall slim rectangular clear glass, pale golden perfume, black spray pump): from left to right black label, white label, white label, white label, black label")
S.update({
 'A2b':("Edit this image: the fabric becomes deep blood-red crimson silk (pure dark red, absolutely no pink, no magenta), a flamenco dancer's huge ruffled skirt sweeping horizontally across the background like a wave in motion, irregular and dynamic, not heart-shaped. The perfume bottle, its label, the smoke, the spotlight, the floor and the framing stay identical.",['A2']),
 'B1':(ED+"Keep the fruit, the water and the red backlight.",['A1','real/nicho.png']),
 'B3':(ED+"Keep the cat.",['A3','real/ext.png']),
 'B4':(ED,['A4','real/ext.png']),
 'B5':(ED+"Keep the lightning and the rain.",['A5','real/nicho.png']),
 'B2':(ED+'Keep the crimson skirt, smoke and spotlight.',['A2b','real/ext.png']),
 'G':(f"The woman from the first reference image (same face, hair, black satin dress) sits behind a polished black marble bar counter at night, leaning forward on her crossed forearms, chin slightly raised, looking straight into the lens with an ironic smile. In front of her, on the counter, close to the camera and in sharp focus, stand {INT5}. "
      f"Exactly five bottles, evenly spaced, not overlapping each other, all upright, labels facing the camera, all bases on the same line at 78% of the frame height, each bottle about 30% of the frame height, below her face so her face is fully visible above them. Dark elegant bar with brass and amber lights out of focus. {LOOK}",['C0','real/nicho.png','real/ext.png']),
 'W':(f"Point-of-view close shot in a dark, elegant bar at night: a woman's elegant hand with short brick-red nails and a black satin dress sleeve-less forearm holds a modern black smartphone upright, vertical, facing the camera straight on, perfectly parallel to the lens, no tilt. The phone screen is a completely flat uniform pure green (#00FF00) with rounded corners, nothing on it, no reflections. The phone fills 72% of the frame height and is centred. The thumb rests on the side, not covering the screen. Brass and amber lights out of focus behind. {LOOK}",['C0']),
 'E':(f"Same vintage walnut and brass hotel elevator as in the first image, at night, seen frontally from the corridor. The woman of the second image (same face, hair, black satin dress) is alone in the center, facing the camera, holding one index finger vertically in front of her closed lips in a 'shhh' gesture, ironic smile in her eyes, looking straight into the lens. The two brass sliding doors are half closed, framing her on both sides. Symmetrical, medium shot from the waist up. {LOOK}",['M1','C0']),
})
if __name__=='__main__':
    many(sys.argv[1:],S)
