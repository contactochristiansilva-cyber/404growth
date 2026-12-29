import imgs; from imgs import *
B=LOOK.replace('rich natural skin texture with pores, ','')
R={'H':'ref/harmony.png','F':'ref/flamenco.png','B':'ref/babycat.png','O':'ref/cadenza.png','A':'ref/aventus.png'}
FID="The perfume bottle is EXACTLY the product in the reference image: same silhouette, cap, colours, label and lettering, reproduced faithfully and in proportion, standing upright, label facing the camera, centred, about 42% of the frame height, its base at 68% of the frame height."
S.update({
 'M2':(f"Close-up of the woman from the reference image (same face), head slightly turned, her eyes looking straight into the lens, the corner of her mouth starting an ironic, seductive half-smile as if keeping a secret. Soft flattering beauty lighting: large soft key light, luminous smooth glowing skin, elegant, glamorous, dark background with brass elevator reflections out of focus, a very thin wisp of perfume mist crossing the light. Face fills most of the frame, eyes at the upper third. {LOOK}".replace('rich natural skin texture with pores','beautiful soft natural skin'),['C0']),
 'A1':(f"{FID} It stands in a shallow black mirror of water; ripe passion fruit halves and golden pineapple pieces around the base, a crown of water droplets frozen in mid-air around the bottle, strong ruby-red backlight glowing through the faceted red glass, black background. {B}",[R['H']]),
 'A2':(f"{FID} It stands on a dark polished wooden stage floor; behind it a deep crimson ruffled flamenco dress skirt whirls through the frame like a wave of silk, dramatic single spotlight from above, thin smoke, black theatre background. {B}",[R['F']]),
 'A3':(f"{FID} It stands on the arm of a cognac suede armchair; right behind it a sleek black cat walks slowly past, its golden eyes glowing at the camera, out of focus; warm honey-amber light, dark room. {B}",[R['B']]),
 'A4':(f"{FID} It stands on the black lacquered lid of a concert grand piano, plum-violet light glowing through the glass, behind it the golden strings and hammers of the open piano out of focus and a pianist's hands on the keys far in the background, dust floating in a spotlight. {B}",[R['O']]),
 'A5':(f"{FID} It stands on wet black volcanic rock in heavy rain at night, a lightning bolt splitting the dark steel-blue sky behind it, water splashing on the rock around the base, cold rim light on the edges of the black bottle and one small warm light on its label. {B}",[R['A']]),
})
if __name__=='__main__':
    if os.path.exists('img/M2.png') and '--m2' in sys.argv: os.rename('img/M2.png','img/M2_old.png')
    many(['M2','A1','A2','A3','A4','A5'],S)
