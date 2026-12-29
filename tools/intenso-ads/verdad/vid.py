from api import *
import vids1, concurrent.futures as cf, cv2
NEG="morphing, distorted face, extra fingers, changing label, warped text, extra bottles, camera shake, cuts, subtitles, text, cartoon, low quality"
V={
'M1':('M1',3,"Slow continuous push-in toward the woman in the center of the elevator. She stays perfectly still, deadpan, staring into the lens, only breathing and one slow blink. The six people around her slowly lean in even closer with their eyes closed, inhaling her scent deeply, entranced. Warm brass light flickers softly. Cinematic, photorealistic, natural motion, no cuts."),
'M2':('M2',3,"Close-up, very slow push-in. She slowly turns her eyes into the lens and the corner of her mouth rises into an ironic, seductive half-smile, as if keeping a secret; then she raises one eyebrow slightly. A thin wisp of perfume mist drifts through the warm light. Lips stay closed, she does not speak. Photorealistic, natural subtle motion, no cuts."),
'A1':('A1c',3,"Extreme slow motion. The crown of water droplets keeps bursting outwards and falling around the bottle, ripples spread over the black water mirror, the ruby-red backlight pulses and glints through the faceted glass. Slow push-in. The perfume bottle stays perfectly still, sharp and unchanged, its label unchanged. No cuts."),
'A2':('A2c',3,"The huge crimson ruffled flamenco skirt whirls powerfully across the background like a wave of silk, the smoke swirls with it under the spotlight. Slow push-in. The perfume bottle in the foreground stays perfectly still, sharp and unchanged, its label unchanged. No cuts."),
'A3':('A3',3,"The sleek black cat walks slowly forward past the bottle along the armchair, its golden eyes locked on the camera, tail curling. Slow push-in, warm lamp light. The perfume bottle stays perfectly still, sharp and unchanged, its label unchanged. No cuts."),
'A4':('A4',3,"The pianist's hands strike a fast passionate passage in the background, the piano hammers and strings vibrate, dust floats in the spotlight, violet light glints through the glass. Slow push-in. The perfume bottle in the foreground stays perfectly still, sharp and unchanged, its label unchanged. No cuts."),
'A5':('A5',3,"Heavy rain falls, water splashes on the black volcanic rock around the bottle, the lightning flashes and flickers violently, lighting up the clouds. Slow push-in. The black perfume bottle stays perfectly still, sharp and unchanged, its label unchanged. No cuts."),
'G3':('G3r',4,"Locked-off static camera, no camera movement at all. The woman behind the counter slowly tilts her head and lets an ironic half-smile grow while looking straight into the lens, blinks once; the amber lights behind her shimmer softly. Lips stay closed, she does not speak. The five perfume bottles on the marble counter stay absolutely still and unchanged. No cuts."),
'E':('Ec',5,"Static camera. The woman keeps her index finger on her closed lips in a 'shhh' gesture, looking straight into the lens, then gives a slow playful wink and an ironic smile, while the two polished brass elevator doors slowly slide closed from both sides until they shut completely in front of her. Lips stay closed. Cinematic, photorealistic, no cuts."),
}

LOCK="Locked-off static camera on a tripod, absolutely no camera movement, no zoom. The perfume bottle in the foreground stays absolutely still and unchanged. "
V.update({
'LY':('LY',4,"Smooth backward tracking shot in slow motion. She walks confidently towards the camera, satin dress flowing, eyes locked on the lens; as she passes, the men and women on both sides turn their heads after her and inhale with their eyes closed. No light effects, no magic, no glowing trails. Photorealistic, natural gait, no cuts."),
'B1':('B1r',3,LOCK+"Extreme slow motion: water droplets fly and fall around it, ripples spread over the black water mirror, the ruby-red light behind pulses. No cuts."),
'B2':('B2c',3,LOCK+"Behind it the huge crimson ruffled flamenco skirt whirls across the background like a wave of silk and the smoke swirls under the spotlight. No cuts."),
'B3':('B3',3,LOCK+"Behind it the black cat slowly walks past, tail curling, its golden eyes locked on the camera. No cuts."),
'B4':('B4',3,LOCK+"The pianist's hands play a fast passionate passage in the background, hammers and strings vibrate, dust floats in the spotlight. No cuts."),
'B5':('B5',3,LOCK+"Heavy rain falls, water splashes on the black volcanic rock around the bottle, lightning flashes and flickers violently in the sky. No cuts."),
})
def omni(k,tag='o'):
    im,d,p=V[k]; f=f'vid/{k}_{tag}.mp4'
    if os.path.exists(f): return k,'ya'
    try:
        u=vids1.upload(f'img/{im}.png'); j=post('/videos/generations',{'model':'gemini-omni-1.2-flash-ext','prompt':p,'duration':d,'resolution':'1080p','aspect_ratio':'9:16','first_frame_image':u}).json(); x=j['data']; x=x[0] if isinstance(x,list) else x
        t=vids1.wait(x['task_id'],f); return k,t
    except Exception as e: return k,'ERR '+str(e)[:300]
def kling(k,tag='k'):
    im,d,p=V[k]; f=f'vid/{k}_{tag}.mp4'
    if os.path.exists(f): return k,'ya'
    try:
        j=post('/videos/generations',{'model':'kling-v3','prompt':p,'negative_prompt':NEG,'mode':'pro','duration':d,'aspect_ratio':'9:16','image_urls':[vids1.upload(f'img/{im}.png')]}).json(); x=j['data']; x=x[0] if isinstance(x,list) else x
        return k,vids1.wait(x['task_id'],f)
    except Exception as e: return k,'ERR '+str(e)[:300]
if __name__=='__main__':
    fn=omni if sys.argv[1]=='o' else kling; b=am.balance()
    with cf.ThreadPoolExecutor(5) as ex:
        for r in ex.map(fn,sys.argv[2:]): print(r,flush=True)
    print('gastado',round(b-am.balance(),3),'queda',am.balance())
