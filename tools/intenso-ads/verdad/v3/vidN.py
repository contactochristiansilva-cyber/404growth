from vid import *
import imgsN; from imgs import many as _m, LOOK
end=" Lips stay closed, nobody speaks. Slow motion, sensual, elegant and restrained, photorealistic, natural subtle motion, no cuts, no text."
V.update({
'N1':('N1',4,"Very slow push-in. The woman breathes in slowly, tilts her head a little more, then gently opens her eyes and turns them into the lens with a calm, knowing half-smile. Behind her the man, eyes closed, slowly inhales the scent near her neck without touching her."+end),
'N2':('N2',4,"Very slow push-in. The index finger rests on her closed lips and does not leave them; the corner of her mouth slowly rises into a sly half-smile; a thin wisp of mist drifts through the light."+end),
'N3':('N3',4,"She walks away very slowly along the corridor, the satin moving softly, and turns her head over her shoulder a little more, eyes locked on the lens, with a slow half-smile. The camera follows smoothly behind her at the same distance."+end)})
if __name__=='__main__':
    ks=sys.argv[1:]; b=am.balance()
    with cf.ThreadPoolExecutor(4) as ex:
        for r in ex.map(omni,ks): print(r,flush=True)
    print('gastado',round(b-am.balance(),3),'queda',am.balance())
