from vid import *
base="Locked-off static camera on a tripod, no camera movement, no zoom. The woman is winking at the camera with one eye closed, holding her index finger vertically on her closed lips in a 'shhh' gesture. "
end=" Her finger and hand stay on her lips, completely still, for the entire shot. Her head does not move. No blinking, no more winks. The background stays completely still, nothing moves in front of her. Lips stay closed, she does not speak. Photorealistic, natural subtle motion, no cuts."
P={'KA':base+"In the first half second the winking eye opens smoothly, and from then on BOTH eyes stay wide open, looking straight into the lens, with a soft complicit half-smile held until the last frame."+end,
'KB':base+"She holds the wink for a brief instant, then opens that eye and keeps both eyes open on the lens, motionless, with a subtle ironic smile, only breathing softly, until the end."+end}
for k,p in P.items(): V[k]=('K1m',6,p)
b=am.balance()
with cf.ThreadPoolExecutor(3) as ex:
    for r in ex.map(omni,P): print(r,flush=True)
print('gastado',round(b-am.balance(),3),'queda',am.balance())
