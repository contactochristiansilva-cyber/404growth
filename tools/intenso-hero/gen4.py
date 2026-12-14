import sys; sys.path.insert(0,'/home/claude/404growth/tools/intenso-ads')
import os; os.environ['AK']=os.path.abspath('.ak')
import am
P=("This is a vertical phone photo whose top part (about the top 36%) and a thin strip at the very bottom are only blurred placeholders. "
"Replace ONLY those blurred areas: at the top a natural, sharp continuation of the same dark red-orange flowing draped fabric backdrop, with the same folds, warm light and colour grading, and at the bottom continue the same dark stone slabs, so both join seamlessly with the photo. "
"Keep everything else exactly identical, pixel for pixel: the same framing, the three perfume bottles, labels, pedestals, gift box, flowers and orange in exactly the same positions and sizes. "
"Do not move, resize or recompose anything. Do not add objects, text or logos.")
print(am.run('gemini-3-pro-image-preview',P,['ref4.jpg'],'9:16','4K','gen4.png'))
