"""Planos (imágenes de referencia) del B-roll de los 5 anuncios de Intenso.
Cada plano es un fotograma 9:16 del que después sale su vídeo (imagen a vídeo).
`ads`: en qué anuncios se usa. `refs`: fotos reales de Intenso (Archivos de Shopify) que Apimart descarga.
Los frascos «caros» son inventados: nunca el diseño de un perfume real (Good Girl, Sauvage…)."""
CDN = 'https://cdn.shopify.com/s/files/1/1026/0240/8263/files/'
R_ESTUDIO = CDN + 'intenso-estudio-esenciales.jpg'
R_MANO = CDN + 'intenso-mano100-esenciales.jpg'
R_TAM = CDN + 'intenso-tamanos-esenciales.jpg'
R_DEC = CDN + 'email-decants-regalo.jpg'
R_RECIBES = CDN + 'intenso-recibes-esenciales.jpg'
R_TRES = CDN + 'intenso-hero-hd.jpg'

STYLE = (
    "Vertical 9:16 cinematic film still from a high-end luxury fragrance commercial. "
    "Low-key lighting, deep blacks and warm shadows; colour palette of black, espresso brown, cinnamon and burnished gold, "
    "soft golden rim light, subtle film grain, shallow depth of field, anamorphic feel, photorealistic, elegant and serious. "
    "Composition rule: the main subject sits in the upper half of the frame (between 15% and 45% of the height); "
    "the band from 45% to 65% of the height is calm, deep shadow or soft out-of-focus background with no highlights and no detail, "
    "because large centred subtitles will be placed there; the bottom part is dark surface or out-of-focus. "
    "No pink anywhere. No text, no letters, no numbers, no logos, no brand names, no watermark")
KEEP_INTENSO = (
    " The Intenso bottle must be exactly the bottle in the reference photo: same shape, same cap, same glass, same label with the same logo, "
    "unchanged and undistorted; it is the only lettering allowed in the image")
DESIGNER_F = ("an invented luxury women's perfume: a deep midnight-blue faceted glass bottle shaped like a tall cut jewel, "
              "with a slim polished gold collar and a gold sphere cap (not any real perfume design)")
DESIGNER_M = ("an invented luxury men's perfume: a heavy rectangular smoky slate-grey glass bottle with bevelled edges "
              "and a tall sculpted brushed-gold cap (not any real perfume design)")
PEDESTAL = "standing alone on a black marble pedestal in an empty dark studio, warm spotlight from above, golden haze"

SHOTS = [
    # ---------- Comunes (se usan en varios anuncios) ----------
    dict(id='C01', ads=[1, 2, 3, 5], t="Móvil en mano de mujer, pantalla negra (aquí va la grabación del buscador)",
         p="Close-up of a woman's elegant hand with nude manicure holding a modern smartphone upright in the upper half of the frame, "
           "the screen is completely black and glossy, facing the camera, in a dark luxurious bedroom at night lit by a warm golden lamp, silk sheets out of focus"),
    dict(id='C02', ads=[4, 5], t="Móvil en mano de hombre, pantalla negra (aquí va la grabación del buscador)",
         p="Close-up of a man's hand with a dark watch and a black knit sleeve holding a modern smartphone upright in the upper half of the frame, "
           "the screen is completely black and glossy, facing the camera, dark wood and leather interior at night, warm golden lamp light"),
    dict(id='C03', ads=[1, 2, 3, 4, 5], refs=[R_ESTUDIO], t="Frasco de Intenso (100 ml Esenciales), plano héroe",
         p="Hero product shot of the Intenso perfume bottle from the reference, standing on a dark walnut and black stone surface, "
           "a slow trail of warm golden light behind it, cinnamon sticks and amber resin softly out of focus in the shadows" + KEEP_INTENSO),
    dict(id='C04', ads=[2, 5], refs=[R_TAM], t="Los tamaños de 30, 50 y 100 ml",
         p="Three Intenso perfume bottles in a row from small to large (30 ml, 50 ml and 100 ml, exactly like the three smaller bottles in the reference, "
           "leave out the big 500 ml bottle) on a dark stone surface, warm golden side light, gold dust in the air" + KEEP_INTENSO),
    dict(id='C05', ads=[1, 2, 3, 4, 5], refs=[R_RECIBES, R_DEC], t="La caja del pedido abierta con los 2 decants de regalo",
         p="Top-down three-quarter view of an opened Intenso shipping box on a dark wooden table, an Intenso bottle inside and, on top, "
           "the two small 3 ml gift decants tied together with a ribbon exactly as in the second reference, warm golden candle light, "
           "dark tissue paper" + KEEP_INTENSO),
    dict(id='C06', ads=[1, 2], t="Una pulverización en la muñeca, a contraluz",
         p="A woman's wrist and hand in the upper half of the frame receiving a single spray of perfume, the fine mist glowing gold in a backlight, "
           "the bottle itself out of frame, black background, cinematic"),
    dict(id='C07', ads=[1, 2, 5], t="Piel con luz cálida (dura de 8 a 12 horas)",
         p="Close-up of a woman's neck and collarbone in the upper half of the frame, soft warm golden light grazing the skin, "
           "a delicate gold chain, dark background, evening atmosphere, calm and sensual but elegant"),
    dict(id='C08', ads=[2], refs=[R_RECIBES], t="El pedido llega a casa",
         p="Hands receiving an Intenso shipping box at the front door of a warm, dimly lit home at dusk, golden hallway light behind, "
           "the box in the upper half of the frame, dark tones" + KEEP_INTENSO),
    dict(id='C09', ads=[1, 2, 3, 4, 5], refs=[R_TRES], t="Cierre: los tres frascos de Intenso (para el logo y la web)",
         p="Three Intenso perfume bottles from the reference standing together on a black marble surface in the upper half of the frame, "
           "dramatic golden backlight, warm haze, plenty of empty dark space around them for a logo" + KEEP_INTENSO),
    dict(id='C10', ads=[2, 5], refs=[R_ESTUDIO], t="Para regalar: el frasco con lazo dorado",
         p="An Intenso perfume bottle with a thin gold satin ribbon tied around its neck, next to a dark wrapped gift box, "
           "warm out-of-focus Christmas lights in gold bokeh behind, dark tones" + KEEP_INTENSO),
    # ---------- 1 · Tenemos que hablar ----------
    dict(id='A1-1', ads=[1], t="«Tenemos que hablar»: el frasco caro solo, frente a ti",
         p="A single bottle of " + DESIGNER_F + " standing on a dark marble vanity, facing the camera like a person about to talk, "
           "one warm spotlight on it, a dark mirror behind, tense and intimate mood"),
    dict(id='A1-2', ads=[1], t="«Soy tu perfume. Sí, el caro»: macro del cristal y el tapón",
         p="Extreme macro of " + DESIGNER_F + ", golden light refracting through the faceted glass and the gold cap, luxurious detail"),
    dict(id='A1-3', ads=[1], t="«Más de cien euros cada vez que me acabo»: casi vacío",
         p="The same " + DESIGNER_F + " almost empty, only a few last drops at the bottom, lying tilted next to its open black gift box "
           "on a dark marble vanity, melancholic warm light"),
    dict(id='A1-4', ads=[1], t="«Me guardas para los sábados»: el cajón de terciopelo",
         p="A dark velvet-lined drawer of a vanity half open, the " + DESIGNER_F + " lying inside it like a treasure, "
           "warm light falling into the drawer, the rest of the room in darkness"),
    dict(id='A1-5', ads=[1], refs=[R_ESTUDIO], t="«Si no notas la diferencia…»: el caro en sombra y el Intenso iluminado",
         p="Two perfume bottles side by side on a black marble surface: on the left " + DESIGNER_F + " fading into shadow, "
           "on the right the Intenso bottle from the reference lit by a warm golden spotlight" + KEEP_INTENSO),
    # ---------- 2 · Tu perfume en 3 segundos ----------
    dict(id='A2-1', ads=[2], t="«Piensa en tu perfume favorito»: mujer con los ojos cerrados",
         p="Portrait of an elegant woman in her thirties with her eyes closed, remembering a scent, face in the upper part of the frame, "
           "warm golden light on one side of her face, dark background, a luxury perfume bottle softly out of focus in the foreground"),
    dict(id='A2-2', ads=[2, 5], t="«Ese de más de 200 euros»: estantería de perfumería de lujo",
         p="A dark luxury perfume boutique shelf with several invented designer perfume bottles of different shapes (no real designs, no labels, no text), "
           "lit by small warm golden spotlights, polished black lacquer and brass, very exclusive atmosphere"),
    # ---------- 3 · Desnudamos un Good Girl (frasco inventado) ----------
    dict(id='A3-1', ads=[3], t="«Esto es un Good Girl… 148 €»: la modelo con el frasco",
         p="An elegant woman model in a black evening dress posing like in a perfume campaign, holding " + DESIGNER_F + " near her face, "
           "her face and the bottle in the upper part of the frame, glamorous golden light, dark studio"),
    dict(id='A3-2', ads=[3], t="«Fuera la modelo»: frasco y caja en el pedestal",
         p="The same " + DESIGNER_F + " next to its black and gold presentation box, " + PEDESTAL),
    dict(id='A3-3', ads=[3], t="«Fuera la caja»: el frasco azul solo",
         p="The same " + DESIGNER_F + " " + PEDESTAL),
    dict(id='A3-4', ads=[3], t="«Fuera el color»: el mismo frasco, en cristal transparente",
         p="The same jewel-shaped faceted bottle with its gold collar and gold sphere cap but now made of completely clear transparent glass, "
           "pale golden perfume inside, " + PEDESTAL),
    dict(id='A3-5', ads=[3], t="«Fuera el frasco de diseño y la marca»: un frasco liso de cristal",
         p="A plain simple cylindrical clear glass perfume bottle with a plain black cap and pale golden perfume inside, no decoration, " + PEDESTAL),
    dict(id='A3-6', ads=[3, 4], refs=[R_ESTUDIO], t="«Eso es Intenso»: el Intenso en el mismo pedestal",
         p="The Intenso perfume bottle from the reference " + PEDESTAL + KEEP_INTENSO),
    # ---------- 4 · Desnudamos un Sauvage (frasco inventado) ----------
    dict(id='A4-1', ads=[4], t="«Esto es un Sauvage… 148 €»: el modelo con el frasco",
         p="A rugged elegant man model in a dark open shirt posing like in a fragrance campaign, holding " + DESIGNER_M + ", "
           "his face and the bottle in the upper part of the frame, dramatic golden dusk light, dark background"),
    dict(id='A4-2', ads=[4], t="«Fuera el modelo»: frasco y caja en el pedestal",
         p="The same " + DESIGNER_M + " next to its matte black presentation box, " + PEDESTAL),
    dict(id='A4-3', ads=[4], t="«Fuera la caja»: el frasco solo, con su tapón de diseño",
         p="The same " + DESIGNER_M + " " + PEDESTAL),
    dict(id='A4-4', ads=[4], t="«Fuera el tapón de diseño»: tapón sencillo",
         p="The same rectangular smoky slate-grey glass bottle, but its sculpted gold cap replaced by a small plain black cap, " + PEDESTAL),
    dict(id='A4-5', ads=[4], t="«Fuera el color»: en cristal transparente",
         p="The same rectangular bevelled bottle with a small plain black cap, now in completely clear transparent glass, "
           "pale amber perfume inside, " + PEDESTAL),
    # A4-6: «fuera el nombre» comparte el frasco liso del A3-5 si encaja; el cierre usa A3-6.
    # ---------- 5 · Desde el 19 de noviembre ----------
    dict(id='A5-1', ads=[5], t="«Lleva desde el 19 de noviembre sin soltar el mando»: salón a oscuras",
         p="A dark living room at night lit only by the cold glow of a large TV screen seen from behind (the screen shows only soft blurred light, nothing recognisable), "
           "a person seen from behind on a sofa holding a generic black game controller, warm golden lamp off to the side, cinematic"),
    dict(id='A5-2', ads=[5], t="Manos en el mando, con la luz de la tele",
         p="Close-up of two hands gripping a generic black game controller (no brand, no recognisable console design) in the upper half of the frame, "
           "lit by flickering TV glow and a warm golden lamp, dark room"),
    dict(id='A5-3', ads=[5], refs=[R_ESTUDIO], t="«Casi tanto como su partida»: el regalo junto al mando",
         p="On a dark wooden coffee table, a generic black game controller lying next to the Intenso perfume bottle from the reference "
           "tied with a thin gold ribbon, warm golden lamp light, the TV glow out of focus behind" + KEEP_INTENSO),
]
