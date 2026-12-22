import am, concurrent.futures as cf
P={'12':"Edit this image. Change only one thing: the head of the figurine behind the counter must be a perfectly smooth blank white sphere, with no eyes, no mouth and no features. Keep everything else exactly the same: composition, figurines, dress, box, trolley, shop, light, framing.",
'14':"Edit this image. Change only the four standing figurines: the two that cover their faces with their hands must now have their arms relaxed down along the body, with smooth blank spherical white heads, and all four are turned towards the walking woman, looking at her. Keep the woman, her long dark scarf, the street, the facades, the light and the framing exactly the same. Neutral black and white."}
b=am.balance()
with cf.ThreadPoolExecutor(2) as ex:
    for r in ex.map(lambda k: am.run('gemini-3-pro-image-preview',P[k],['img/v1/%s.png'%k],'16:9','2K','img/%s.png'%k), P): print(r)
print('gastado',b-am.balance(),'saldo',am.balance())
