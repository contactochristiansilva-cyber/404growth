from api import *
import concurrent.futures as cf
LOOK=("Vertical 9:16 photoreal film still from a high-end cinematic perfume commercial, shot on 35mm anamorphic film by a master cinematographer, low-key chiaroscuro lighting, deep blacks, "
"warm amber and brass practical lights, subtle film grain, shallow depth of field, rich natural skin texture with pores, no text, no watermark, no captions")
HER=("a strikingly beautiful Spanish woman in her early thirties, original face not resembling any celebrity: strong dark eyebrows, deep brown eyes, defined cheekbones, small beauty mark on the left cheek, glossy dark brown hair "
"swept back in a sleek low bun, understated makeup with a deep brick-red matte lip, small gold earrings, a black silk satin slip dress with thin straps")
S={
 'C0':(f"Close-up portrait of {HER}. She looks straight into the lens with calm, ironic confidence. Dark burgundy-black background, one warm side light. {LOOK}",[]),
 'M1':(f"Surreal, instantly arresting frame inside a small vintage hotel elevator with dark walnut and brushed brass walls at night. In the exact center stands the woman from the reference image (same face, hair, dress), facing the camera, perfectly still, deadpan, looking straight into the lens. "
       f"Around her six elegant strangers in evening wear, men and women of different ages (all adults, 30 to 70), are all leaning in very close towards her neck and shoulders with their eyes closed, noses near her skin, smelling her perfume, entranced, like a renaissance painting. Nobody touches her. Symmetrical composition, eye level, medium shot from the waist up. {LOOK}",['C0']),
 'M2':(f"Extreme close-up of the woman from the reference image (same face), three-quarter profile turning her eyes to the lens, the corner of her mouth starting an ironic half-smile, sharp catchlight in the eye, elevator brass reflections out of focus behind her, a thin wisp of perfume mist in the light. Face fills the frame, her eyes at the upper third. {LOOK}",['C0']),
}
def run(k,S=S,model='gemini-3-pro-image-preview'):
    f=f'img/{k}.png'
    if os.path.exists(f): return k,'ya'
    p,r=S[k]; r=[x if '/' in x else f'img/{x}.png' for x in r]
    for t in range(2):
        try: return k,am.run(model,p,r,'9:16','2K',f)
        except Exception as e: er=str(e)[:250]
    return k,'ERR '+er
def many(ks,S=S):
    b=am.balance()
    with cf.ThreadPoolExecutor(5) as ex:
        for r in ex.map(lambda k:run(k,S),ks): print(r,flush=True)
    print('gastado',round(b-am.balance(),3),'queda',am.balance())
if __name__=='__main__':
    many(['C0']); many(['M1','M2'])
